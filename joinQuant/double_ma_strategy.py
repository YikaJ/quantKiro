# -*- coding: utf-8 -*-
# 经典双均线择时策略（JoinQuant）
# 思路：以沪深300（000300.XSHG）短/长均线作为风控开关，在强势时持有沪深300ETF（510300.XSHG），弱势时持有现金
# 规范对齐：.kiro/specs/quant-kiro/{requirements.md, design.md, tasks.md}

from jqdata import *
import pandas as pd
import numpy as np

# ============ 生命周期 ============

def initialize(context):
    """
    初始化：基准、实盘价、佣金，参数与调度
    """
    set_benchmark('000300.XSHG')
    set_option('use_real_price', True)
    # 成本按需调整；这里设置为接近0以便研究，不作为真实费用建议
    set_order_cost(OrderCost(close_tax=0, open_commission=0, close_commission=0, min_commission=0), type='stock')

    # 风险与参数（R4.1）
    context.risk = dict(
        max_weight=0.98,        # 单标的上限占比（针对 ETF）
        min_cash_ratio=0.02     # 现金保留比例
    )
    context.ma = dict(short=20, long=60)  # 均线窗口（R4.1）
    context.target_security = '510300.XSHG'  # 目标 ETF（R4.1）
    context.risk_on = False  # 默认谨慎（R1.2）
    context.timing_cache = dict(ma_s=None, ma_l=None)  # 最近一次信号值缓存

    # 调度：同一开盘先更新信号，再执行调仓（R4.2）
    run_daily(update_timing_signal, time='open')
    run_daily(daily_rebalance, time='open')

    log.info('[init] benchmark=000300.XSHG, target=%s, ma=(%d,%d), risk=%s' %
             (context.target_security, context.ma['short'], context.ma['long'], context.risk))


def before_trading_start(context):
    # 可扩展：黑名单、白名单等。此策略无需处理
    pass


# ============ 择时信号（R1.*） ============

def update_timing_signal(context):
    """
    使用 fq='pre' 的沪深300收盘价，以 context.previous_date 为数据上限，
    计算短/长均线并更新 risk_on（R1.1、R1.2、R1.3）
    """
    try:
        long_n = int(context.ma['long'])
        short_n = int(context.ma['short'])
        n = max(120, long_n + 20)  # 充足缓冲，以确保滚动均线稳定
        closes = get_price(
            '000300.XSHG',
            count=n,
            end_date=context.previous_date,
            frequency='daily',
            fields=['close'],
            fq='pre'
        )['close']

        if closes is None or len(closes) < long_n:
            log.warn('[timing] insufficient data: len(closes)=%s, need>=%s' % (0 if closes is None else len(closes), long_n))
            return

        ma_s = closes.rolling(short_n).mean().iloc[-1]
        ma_l = closes.rolling(long_n).mean().iloc[-1]

        if pd.isna(ma_s) or pd.isna(ma_l):
            log.warn('[timing] MA contains NaN: ma_s=%s, ma_l=%s' % (ma_s, ma_l))
            return

        new_risk_on = bool(ma_s > ma_l)  # 相等视为 False（R1.2）
        if new_risk_on != context.risk_on:
            log.info('[timing] switch risk_on: %s -> %s (ma_s=%.4f, ma_l=%.4f)' % (context.risk_on, new_risk_on, ma_s, ma_l))
        else:
            log.info('[timing] risk_on=%s (ma_s=%.4f, ma_l=%.4f)' % (new_risk_on, ma_s, ma_l))

        context.risk_on = new_risk_on
        context.timing_cache['ma_s'] = float(ma_s)
        context.timing_cache['ma_l'] = float(ma_l)

    except Exception as e:
        log.error('[timing][error] %s' % e)


# ============ 交易辅助与风控（R3.*） ============

def is_tradable(security):
    """
    可交易性检查：停牌、ST、涨跌停、无价格（R3.1）
    T+1：对股票适用。目标标的是 ETF，通常不受 T+1 卖出限制；此处忽略。
    """
    try:
        cd = get_current_data()
        info = cd.get(security)
        if not info:
            return False, 'no_current_data'

        if getattr(info, 'paused', False):
            return False, 'paused'

        if getattr(info, 'is_st', False):
            return False, 'st'

        price = getattr(info, 'last_price', None)
        if price is None or np.isnan(price):
            return False, 'no_price'

        hi_limit = getattr(info, 'high_limit', None)
        if hi_limit is not None and price >= hi_limit:
            return False, 'limit_up'

        lo_limit = getattr(info, 'low_limit', None)
        if lo_limit is not None and price <= lo_limit:
            return False, 'limit_down'

        return True, ''
    except Exception as e:
        return False, 'check_error:%s' % e


def clear_positions(context):
    """
    清空所有持仓（R2.2）
    """
    for s in list(context.portfolio.positions.keys()):
        try:
            order_target_value(s, 0)
        except Exception as e:
            log.error('[clear][%s] %s' % (s, e))


# ============ 调仓（R2.*） ============

def daily_rebalance(context):
    """
    当日开盘调仓：risk_on=True → 建仓/加仓目标 ETF；risk_on=False → 清仓仅持现金
    满足：目标价值 = min( (1-min_cash_ratio)*总资产, max_weight*总资产 )（R2.1）
    """
    s = context.target_security
    try:
        if not context.risk_on:
            # 风险关闭：清仓
            if s in context.portfolio.positions:
                tradable, reason = is_tradable(s)
                if not tradable:
                    log.warn('[rebalance][risk_off] cannot sell %s due to %s' % (s, reason))
                try:
                    order_target_value(s, 0)
                    log.info('[rebalance][risk_off] order_target_value(%s, 0)' % s)
                except Exception as e:
                    log.error('[rebalance][risk_off][order_error] %s' % e)
            # 防御性清理其他资产（理论上不应存在）
            for other in list(context.portfolio.positions.keys()):
                if other != s:
                    try:
                        order_target_value(other, 0)
                        log.info('[rebalance][risk_off] order_target_value(%s, 0)' % other)
                    except Exception as e:
                        log.error('[rebalance][risk_off][order_error][%s] %s' % (other, e))
            return

        # 风险开启：建仓/持有 ETF
        tradable, reason = is_tradable(s)
        if not tradable:
            log.warn('[rebalance][risk_on] %s not tradable: %s' % (s, reason))
            return

        total = context.portfolio.total_value
        max_cap = context.risk.get('max_weight', 1.0) * total
        desired = max(0.0, (1.0 - context.risk.get('min_cash_ratio', 0.0)) * total)
        target_value = min(desired, max_cap)

        # 清理非目标持仓（幂等）
        for other in list(context.portfolio.positions.keys()):
            if other != s:
                try:
                    order_target_value(other, 0)
                except Exception as e:
                    log.error('[rebalance][risk_on][clean][%s] %s' % (other, e))

        # 下单至目标价值
        try:
            order_target_value(s, target_value)
            log.info('[rebalance][risk_on] order_target_value(%s, %.2f), total=%.2f, desired=%.2f, cap=%.2f' %
                     (s, target_value, total, desired, max_cap))
        except Exception as e:
            log.error('[rebalance][risk_on][order_error] %s' % e)

    except Exception as e:
        log.error('[rebalance][error] %s' % e)