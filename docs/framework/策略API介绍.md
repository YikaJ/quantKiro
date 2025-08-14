# 策略API介绍

## 注意事项

如需使用策略组合或分仓操作，请看策略组合操作.

如需使用策略组合或分仓操作，请看策略组合操作.

## 策略设置函数

## 数据获取函数

小提示：

小提示：

## jqlib

## 数据处理函数

## 组合优化函数

优化函数, 用于计算在某些约束条件下的最优组合权重

优化函数, 用于计算在某些约束条件下的最优组合权重

## 交易函数

提示

提示

## 对象♠

## 其他函数

## 策略组合操作

## Tick 级策略专用函数

Tick级回测模拟需要权限才可以开通：立即加入会员获取tick权限或者使用积分兑换tick权限

注意Tick级回测必须使用真实价格模式，设置方式详见设置真实价格模式

注意run_daily(??,'every_bar')注册的函数及handle_data不会在tick频率的策略中调用)

Tick级回测模拟需要权限才可以开通：立即加入会员获取tick权限或者使用积分兑换tick权限

注意Tick级回测必须使用真实价格模式，设置方式详见设置真实价格模式

注意run_daily(??,'every_bar')注册的函数及handle_data不会在tick频率的策略中调用)

## 融资融券专用函数

初始化的仓位是不允许直接进行融资融券操作的，因为初始默认 subportfolios[0] 中 SubPortfolioConfig 的 type = 'stock'，只允许买卖股票与场内基金等。

因此要进行融资融券，您需要设定 SubPortfolioConfig 的 type = 'stock_margin'，具体方法如下：

注意：get_marginsec_stocks和get_margincash_stocks无法获取当前未完结交易日的数据，因为交易所的数据尚未生成。

```python
portfolio_optimizer(date, securities, target, constraints, bounds=[Bound(0.0, 1.0)], default_port_weight_range=[0.0, 1.0], ftol=1e-9, return_none_if_fail=True)
```

```python
portfolio_optimizer(date, securities, target, constraints, bounds=[Bound(0.0, 1.0)], default_port_weight_range=[0.0, 1.0], ftol=1e-9, return_none_if_fail=True)
```

```python
# 回测时间段2019-06-03到2019-06-04，运行频率设置为tick
# 初始化
def initialize(context):
    # 获取起始资金
    init_cash = context.portfolio.starting_cash
    # 交易品种为期货
    set_subportfolios([SubPortfolioConfig(cash=init_cash, type='futures')])
    # 定义一个全局变量, 保存要操作的期货
    g.code1 = 'RB1909.XSGE'

    # 08:30运行自定义开盘前运行函数
    run_daily(before_market_open, time='08:30', reference_security='RB9999.XSGE')
    # 15:30运行自定义收盘后运行函数
    run_daily(after_market_open, time='15:30', reference_security='RB9999.XSGE')

# 开盘前运行函数
def before_market_open(context):
    # 订阅要操作的期货
    subscribe(g.code1, 'tick')

# 有tick事件时运行函数
def handle_tick(context, tick):
    # 获取最新的 tick 数据
    tick_data = get_current_tick(g.code1)
    print(tick_data)

# 收盘后运行函数
def after_market_close(context):
    # 取消今天订阅的标的
    unsubscribe_all()
```

```python
# 导入函数库
import jqdata
def initialize(context):
    set_benchmark('000300.XSHG')
    set_option('use_real_price', True)
    set_order_cost(OrderCost(close_tax=0.001, open_commission=0.0003, close_commission=0.0003, min_commission=5), type='stock')

def before_trading_start(context):
    subscribe('000001.XSHE','tick')

def handle_tick(context, tick):
    log.info(tick)

def after_trading_end(context):
    unsubscribe_all()
```

```python
# 回测时间段2019-06-03到2019-06-04，运行频率设置为tick
# 初始化
def initialize(context):
    # 获取起始资金
    init_cash = context.portfolio.starting_cash
    # 交易品种为期货
    set_subportfolios([SubPortfolioConfig(cash=init_cash, type='futures')])
    # 定义一个全局变量, 保存要操作的期货
    g.code1 = 'RB1909.XSGE'

    # 08:30运行自定义开盘前运行函数
    run_daily(before_market_open, time='08:30', reference_security='RB9999.XSGE')
    # 15:30运行自定义收盘后运行函数
    run_daily(after_market_open, time='15:30', reference_security='RB9999.XSGE')

# 开盘前运行函数
def before_market_open(context):
    # 订阅要操作的期货
    subscribe(g.code1, 'tick')

# 有tick事件时运行函数
def handle_tick(context, tick):
    # 获取最新的 tick 数据
    tick_data = get_current_tick(g.code1)
    print(tick_data)

# 收盘后运行函数
def after_market_close(context):
    # 取消今天订阅的标的
    unsubscribe_all()
```

```python
# 导入函数库
import jqdata
def initialize(context):
    set_benchmark('000300.XSHG')
    set_option('use_real_price', True)
    set_order_cost(OrderCost(close_tax=0.001, open_commission=0.0003, close_commission=0.0003, min_commission=5), type='stock')

def before_trading_start(context):
    subscribe('000001.XSHE','tick')

def handle_tick(context, tick):
    log.info(tick)

def after_trading_end(context):
    unsubscribe_all()
```

```python
def initialize(context):

    ## 设置单个账户
    # 获取初始资金
    init_cash = context.portfolio.starting_cash 
    # 设定账户为融资融券账户，初始资金为 init_cash 变量代表的数值（如不使用设置多账户，默认只有subportfolios[0]一个账户，Portfolio 指向该账户。）
    set_subportfolios([SubPortfolioConfig(cash=init_cash, type='stock_margin')])

    — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — —
    ## 设置多个账户
    # 获取初始资金，并等分为三份
    init_cash = context.portfolio.starting_cash/3
    # 设定subportfolios[0]为 股票和基金仓位，初始资金为 init_cash 变量代表的数值
    # 设定subportfolios[1]为 金融期货仓位，初始资金为 init_cash 变量代表的数值
    # 设定subportfolios[2]为 融资融券账户，初始资金为 init_cash 变量代表的数值
    set_subportfolios([SubPortfolioConfig(cash=init_cash, type='stock'),\
                       SubPortfolioConfig(cash=init_cash, type='index_futures'),\
                       SubPortfolioConfig(cash=init_cash, type='stock_margin')])
```

- 【取数据函数】【其它函数】目录中带有"♠" 标识的API是 "回测环境/模拟"专用的API，不能在研究模块中调用。整个 【jqdata 模块】在研究环境与回测环境下都可以使用.
- 所有价格单位是元
- 时间表示: 所有时间都是北京时间, 时区:UTC+8 所有时间都是datetime.datetime对象
- 每个交易日结束时自动撤销所有未完成订单， 例如A股是在17:00之后。
- 下文中提到 Context, SecurityUnitData, Portfolio, Position, Order 对象都是只读的, 尝试修改他们会报错或者无效.
- 没有python基础的同学请注意, 有的函数的定义中, 某些参数是有值的, 这个值是参数的默认值, 这个参数是可选的, 可以不传.
- 回测和模拟中，每日下单的最大数量为10000笔

- 【取数据函数】【其它函数】目录中带有"♠" 标识的API是 "回测环境/模拟"专用的API，不能在研究模块中调用。整个 【jqdata 模块】在研究环境与回测环境下都可以使用.
- 所有价格单位是元
- 时间表示: 所有时间都是北京时间, 时区:UTC+8 所有时间都是datetime.datetime对象
- 每个交易日结束时自动撤销所有未完成订单， 例如A股是在17:00之后。
- 下文中提到 Context, SecurityUnitData, Portfolio, Position, Order 对象都是只读的, 尝试修改他们会报错或者无效.
- 没有python基础的同学请注意, 有的函数的定义中, 某些参数是有值的, 这个值是参数的默认值, 这个参数是可选的, 可以不传.
- 回测和模拟中，每日下单的最大数量为10000笔

- 在日级策略中可以获取分钟级K线数据，反之亦然；
- 取多支标的的数据时，不要获取交易时段不同的标的（例如：不同交易时间的期货标的），否则会报错；
- 天、分钟、tick行情里成交量单位是股，复权数据中成交量也是复权后的成交量；
- 更多数据，请访问数据页面查看。
- 聚宽目前提供哪些数据及数据更新频率
- 获取频率非一天或者非一分钟的数据，请使用get_bars.
- 获取数据参考教程： 聚宽新手指南-获取数据教程 数据相关教程 Query及查询财务数据的简单教程 数据常见疑问汇总 数据获取问题快问快答 JQData安装的问题 常用数据获取及计算系列 外部数据获取及分享 【集合贴】数据相关 【API解析】有关数据获取方法 【API解析】get_bars 定义和逻辑

- 在日级策略中可以获取分钟级K线数据，反之亦然；
- 取多支标的的数据时，不要获取交易时段不同的标的（例如：不同交易时间的期货标的），否则会报错；
- 天、分钟、tick行情里成交量单位是股，复权数据中成交量也是复权后的成交量；
- 更多数据，请访问数据页面查看。
- 聚宽目前提供哪些数据及数据更新频率
- 获取频率非一天或者非一分钟的数据，请使用get_bars.
- 获取数据参考教程： 聚宽新手指南-获取数据教程 数据相关教程 Query及查询财务数据的简单教程 数据常见疑问汇总 数据获取问题快问快答 JQData安装的问题 常用数据获取及计算系列 外部数据获取及分享 【集合贴】数据相关 【API解析】有关数据获取方法 【API解析】get_bars 定义和逻辑

- 参数 date: 优化发生的日期，请注意未来函数 securities: 股票代码列表 target: 优化目标函数，只能选择一个，目标函数详见下方 constraints: 限制函数，用以对组合总权重进行限制，可设置一个或多个相同/不同类别的函数，限制函数详见下方 bounds: 边界函数，用以对组合中单标的权重进行限制，可设置一个或多个相同/不同类别的函数，边界函数详见下方。如果不填，默认为 Bound(0., 1.)；如果有多个 bound，则一只股票的权重下限取所有 Bound 的最大值，上限取所有 Bound 的最小值 default_port_weight_range: 长度为2的列表，默认的组合权重之和的范围，默认值为 [0.0, 1.0]。如果限制函数(constraints) 中没有 WeightConstraint 或 WeightEqualConstraint 限制，则会添加 WeightConstraint(low=default_port_weight_range[0], high=default_port_weight_range[1]) 到 constraints列表中。 ftol: 默认为 1e-9，优化函数触发结束的函数值。当求解结果精度不够时可以适当降低 ftol 的值，当求解时间过长时可以适当提高 ftol 值 return_none_if_fail: 默认为 True，如果优化失败，当 return_none_if_fail 为 True 时返回 None，为 False 时返回全为 0 的组合权重

- 参数 date: 优化发生的日期，请注意未来函数 securities: 股票代码列表 target: 优化目标函数，只能选择一个，目标函数详见下方 constraints: 限制函数，用以对组合总权重进行限制，可设置一个或多个相同/不同类别的函数，限制函数详见下方 bounds: 边界函数，用以对组合中单标的权重进行限制，可设置一个或多个相同/不同类别的函数，边界函数详见下方。如果不填，默认为 Bound(0., 1.)；如果有多个 bound，则一只股票的权重下限取所有 Bound 的最大值，上限取所有 Bound 的最小值 default_port_weight_range: 长度为2的列表，默认的组合权重之和的范围，默认值为 [0.0, 1.0]。如果限制函数(constraints) 中没有 WeightConstraint 或 WeightEqualConstraint 限制，则会添加 WeightConstraint(low=default_port_weight_range[0], high=default_port_weight_range[1]) 到 constraints列表中。 ftol: 默认为 1e-9，优化函数触发结束的函数值。当求解结果精度不够时可以适当降低 ftol 的值，当求解时间过长时可以适当提高 ftol 值 return_none_if_fail: 默认为 True，如果优化失败，当 return_none_if_fail 为 True 时返回 None，为 False 时返回全为 0 的组合权重

- 所有下单函数可以在 handle_data中 与 定时运行函数 的 time 参数为 "every_bar"或具体的时间点（例如:time='10:00'）时使用
- 创建订单失败（返回None）的可能原因： 股票停牌；标的代码错误、已退市、未上市；账户错误(如给股票下单,指定pindex为期货账户)；调整下单手数为0；股票下空单等
- 了解更多:关于下单函数的说明

- 所有下单函数可以在 handle_data中 与 定时运行函数 的 time 参数为 "every_bar"或具体的时间点（例如:time='10:00'）时使用
- 创建订单失败（返回None）的可能原因： 股票停牌；标的代码错误、已退市、未上市；账户错误(如给股票下单,指定pindex为期货账户)；调整下单手数为0；股票下空单等
- 了解更多:关于下单函数的说明

- 股票部分：支持 2017-01-01 至今的tick数据，提供买五卖五数据，每3秒一次快照
- 期货部分：支持 2010-01-01 至今的tick数据，提供买一卖一数据，每0.5秒一次快照
- 场内基金：支持 2019-01-01 至今的tick数据，提供买五卖五盘口数据，每3秒一次快照
- 指数：支持 2017-01-01 至今的tick数据，每3秒一次快照

- 股票部分：支持 2017-01-01 至今的tick数据，提供买五卖五数据，每3秒一次快照
- 期货部分：支持 2010-01-01 至今的tick数据，提供买一卖一数据，每0.5秒一次快照
- 场内基金：支持 2019-01-01 至今的tick数据，提供买五卖五盘口数据，每3秒一次快照
- 指数：支持 2017-01-01 至今的tick数据，每3秒一次快照

### set_benchmark

默认我们选定了沪深300指数的每日价格作为判断您策略好坏和一系列风险值计算的基准. 您也可以使用set_benchmark指定其他股票/指数/ETF/自定义组合的价格作为基准。

#### 参数

- security:股票/指数/ETF代码，或者一个dict，key为股票/指数/ETF代码，value为小于1的浮点数，代表对应标的的权重，权重之和必须小于等于1（小于1代表基准中部分资金闲置）。

#### 返回值

None

#### 示例

```python
set_benchmark('600000.XSHG')
```
```python
set_benchmark({'000001.XSHG':0.5,'000300.XSHG':0.3,'600000.XSHG':0.2})
```


### set_order_cost

指定每笔交易要收取的手续费, 系统会根据用户指定的费率计算每笔交易的手续费

#### 参数

- cost: OrderCost 对象
- open_tax，买入时印花税 (只股票类标的收取，基金与期货不收)
- close_tax，卖出时印花税 (只股票类标的收取，基金与期货不收)
- open_commission，买入时佣金
- close_commission, 卖出时佣金
- close_today_commission, 平今仓佣金
- min_commission, 最低佣金，不包含印花税
- type: 股票、场内基金、场内交易的货币基金、分级A基金、分级B基金、分级母基金、金融期货、期货、债券基金、股票基金、QDII 基金、混合基金，'stock'/ 'fund' / 'mmf' /'fja'/'fjb'/ 'fjm'/ 'index_futures' / 'futures' / 'bond_fund' / 'stock_fund' / 'QDII_fund' / / ‘mixture_fund' /
- ref: 参考代码，支持股票代码/基金代码/期货合约代码，以及期货的品种，如 '000001.XSHE'/'510180.XSHG'/'IF1709'/'IF'/'000300.OF'

#### 示例

```python
# 股票类每笔交易时的手续费是：买入时佣金万分之三，卖出时佣金万分之三加千分之一印花税, 每笔交易佣金最低扣5块钱
set_order_cost(OrderCost(open_tax=0, close_tax=0.001, open_commission=0.0003, close_commission=0.0003, close_today_commission=0, min_commission=5), type='stock')

# 期货类每笔交易时的手续费是：买入时万分之0.23,卖出时万分之0.23,平今仓为万分之23
set_order_cost(OrderCost(open_tax=0, close_tax=0, open_commission=0.000023, close_commission=0.000023, close_today_commission=0.0023, min_commission=0), type='index_futures')

# 单独设置 000300.XSHG 的费用
set_order_cost(OrderCost(open_tax=0, close_tax=0.001, open_commission=0.0003, close_commission=0.0003, close_today_commission=0, min_commission=5), type='stock', ref='000300.XSHG')

# 设置所有期货（包括金融指数期货）的费用
set_order_cost(OrderCost(open_tax=0, close_tax=0.001, open_commission=0.0003, close_commission=0.0003, close_today_commission=0, min_commission=5), type='futures')

# 对 IF/IH/IC 三个品种有效
set_order_cost(OrderCost(open_tax=0, close_tax=0.001, open_commission=0.0003, close_commission=0.0003, close_today_commission=0, min_commission=5), type='index_futures')

# 单独设置AU期货品种的费用
set_order_cost(OrderCost(open_tax=0, close_tax=0.001, open_commission=0.0003, close_commission=0.0003, close_today_commission=0, min_commission=5), type='futures', ref='AU')

# 单独设置AU1709合约的费用
set_order_cost(OrderCost(open_tax=0, close_tax=0.001, open_commission=0.0003, close_commission=0.0003, close_today_commission=0, min_commission=5), type='futures', ref='AU1709')
```


### set_slippage

设定滑点，回测/模拟时有效.

#### 参数

- type：交易品种，支持股票、基金、金融期货、期货、债券基金、股票基金、QDII 基金、货币基金、混合基金，'stock'/ 'fund' / 'index_futures' （金融期货）/ 'futures'（包含股指期货和商品期货） / 'bond_fund' / 'stock_fund' / 'QDII_fund' / 'money_market_fund' / ‘mixture_fund' 。为None时则应用于全局。当type被设定而ref为None时，表示将滑点应用于交易品种为type的所有交易标的。
- ref: 标的代码。如要为特定交易标的单独设置滑点，必须同时设置type为交易标的的交易品种。


### use_real_price

每天看到的当天的价格都是真实的(不复权的)

#### 参数

- value: True / False

#### 示例

```python
# 开启动态复权模式
set_option('use_real_price', True)
```

#### 注意事项

(1)对期货不生效,对场内基金会生效, 但因场内基金在拆分/合并时除权日披露不标准,目前采用的是折算基准日，和实际除权日可能有差异，鉴于此原因不建议给含有场内基金的策略开启动态复权 (2) 设置 use_real_price 为 True之后, 如下的按天回测的代码是不对的：


### order_volume_ratio

设定成交量比例，根据实际行情限制每个订单的成交量.

#### 参数

- value: value 是一个 float 值, 默认为1.0, 根据实际行情限制每个订单的成交量. 对于每一笔订单： 如果是市价单, 成交量不超过: 每日成交量 * value 如果是限价单, 限价单撮合时设定分价表中每一个价格的成交量的比率, 假设某一分钟分价表如下: 价格 成交量 10.0 10 10.1 11 10.2 12 撮合时, 按价格 10.0 成交 10 * value 股, 按价格 10.1 成交 11 * value 股, 按价格 10.2 成交 12 * value 股
- 对于每一笔订单： 如果是市价单, 成交量不超过: 每日成交量 * value 如果是限价单, 限价单撮合时设定分价表中每一个价格的成交量的比率, 假设某一分钟分价表如下: 价格 成交量 10.0 10 10.1 11 10.2 12 撮合时, 按价格 10.0 成交 10 * value 股, 按价格 10.1 成交 11 * value 股, 按价格 10.2 成交 12 * value 股
- 如果是市价单, 成交量不超过: 每日成交量 * value
- 如果是限价单, 限价单撮合时设定分价表中每一个价格的成交量的比率, 假设某一分钟分价表如下: 价格 成交量 10.0 10 10.1 11 10.2 12
- 撮合时, 按价格 10.0 成交 10 * value 股, 按价格 10.1 成交 11 * value 股, 按价格 10.2 成交 12 * value 股
参数表格:
| 价格 | 成交量 |
| --- | --- |
| 10.0 | 10 |
| 10.1 | 11 |
| 10.2 | 12 |

#### 示例

```python
# 设定成交量比例
set_option('order_volume_ratio', 0.25) # 成交量不超过总成交量的四分之一
```

#### 注意事项

当下单量超过了当日全市场所有的成交量，系统成交数量是直接取全市场所有的成交量


### match_with_order_book

#### 参数

- value: 默认关闭
- True，开启，使用盘口进行撮合，撮合方式详见订单处理
- False，关闭，使用 Bar 进行撮合，撮合方式详见订单处理


### set_universe(history专用)

设置或者更新此策略要操作的股票池 context.universe. 请注意:

#### 参数

- security_list: 股票列表

#### 返回值

None

#### 示例

```python
set_universe(['000001.XSHE', '600000.XSHG'])
```


### set_commission(已废弃)

指定每笔交易要收取的手续费, 系统会根据用户指定的费率计算每笔交易的手续费

#### 参数

- PerTrade.buy_cost，买入时手续费
- PerTrade.sell_cost，卖出时手续费
- PerTrade.min_cost，最少的手续费


### disable_cache

在默认情况下系统启用了缓存以加快运行速度，但在策略内存占用较大时容易超过设置的内存上限而触发系统杀死进程。若用户反复出现策略因内存占用超限而被终止的情况，可以考虑在initialize函数中调用disable_cache来关闭缓存机制。

#### 注意事项

。


### 实验性设置项

为了方便用户进行策略研究，我们开放了部分实验性的设置项。开启这些设置项后，系统将允许策略进行一些不符合交易规则的非常规操作。


### avoid_future_data

设置回测是否开启避免未来数据模式，默认关闭 【API解析】避免未来数据

#### 参数

- False, 关闭，回测可能带入未来数据
- True,开启，系统会提示或者处理未来数据

#### 注意事项

- avoid_future_data只是帮助大家在写策略过程中，避免一些常见引入未来数据的问题；
- avoid_future_data不是万能的，不是包含所有检测未来数据的方法；
- 写策略过程中，如果引入外部数据(自己本地数据、连网获取数据等)也有可能带入未来数据，这些使用avoid_future_data是检测不到的；
- 策略中设置固定的股票池，设置固定时间点交易一些标的，也有可能引入未来数据，例如设置一些历史上涨幅比较大的标的在低点买入高点卖出；


### get_price

获取一支或者多只股票的行情数据, 按天或者按分钟，这里在使用时注意 end_date 的设置， 传入的值不要大于context.current_dt，否则会引入未来函数。

#### 参数

- security: 一支股票代码或者一个股票代码的list
- count: 与 start_date 二选一，不可同时使用. 数量, 返回的结果集的行数, 即表示获取 end_date 之前几个 frequency 的数据
- start_date: 与 count 二选一，不可同时使用. 字符串或者 datetime.datetime/datetime.date 对象, 开始时间. 如果 count 和 start_date 参数都没有, 则 start_date 生效, 值是 '2015-01-01'. 注意: 当取分钟数据时, 时间可以精确到分钟, 比如: 传入 datetime.datetime(2015, 1, 1, 10, 0, 0) 或者 '2015-01-01 10:00:00'. 当取分钟数据时, 如果只传入日期, 则日内时间是当日的 00:00:00. 当取天数据时, 传入的日内时间会被忽略
- end_date: 格式同上, 结束时间, 默认是'2015-12-31', 包含此日期. 注意: 当取分钟数据时, 如果 end_date 只有日期, 则日内时间等同于 00:00:00, 所以返回的数据是不包括 end_date 这一天的.
- frequency: 单位时间长度, 几天或者几分钟, 现在支持'Xd','Xm', 'daily'(等同于'1d'), 'minute'(等同于'1m'), X是一个正整数, 分别表示X天和X分钟(不论是按天还是按分钟回测都能拿到这两种单位的数据), 注意, 当X > 1时, fields只支持['open', 'close', 'high', 'low', 'volume', 'money']这几个标准字段,合成数据的逻辑见下文. 默认值是daily
- fields: 字符串list, 选择要获取的行情数据字段, 默认是None(表示['open', 'close', 'high', 'low', 'volume', 'money']这几个标准字段), 支持SecurityUnitData里面的所有基本属性,，包含：['open', 'close', 'low', 'high', 'volume', 'money', 'factor', 'high_limit','low_limit', 'avg', 'pre_close', 'paused','open_interest'],其中paused为1表示停牌。
- skip_paused: 是否跳过不交易日期(包括停牌, 未上市或者退市后的日期). 如果不跳过, 停牌时会使用停牌前的数据填充(具体请看SecurityUnitData的paused属性), 上市前或者退市后数据都为 nan, 但要注意: 默认为 False 当 skip_paused 是 True 时, 获取多个标的时需要将panel参数设置为False(panel结构需要索引对齐)
- fq: 复权选项(对股票/基金的价格字段、成交量字段及factor字段生效) : 'pre', 前复权(根据'use_real_price'选项不同含义会有所不同, 参见[set_option]), 默认是前复权 None,不复权, 返回实际价格 'post',后复权
- panel：在pandas 0.25版后，panel被彻底移除。获取多标的数据时建议设置panel为False，返回等效的dataframe
- fill_paused：对于停牌股票的价格处理，默认为True；True表示用pre_close价格填充；False 表示使用NAN填充停牌的数据。
参数表格:
| --- | open | close | high | low | volume | money |
| --- | --- | --- | --- | --- | --- | --- |
| 2015-01-05 | 3566.09 | 3641.54 | 3669.04 | 3551.51 | 451198098.0 | 519849817448.0 |
| 2015-01-06 | 3608.43 | 3641.06 | 3683.23 | 3587.23 | 420962185.0 | 498529588258.0 |
- 如果是多支股票, 则返回[pandas.Panel]对象, 里面是很多[pandas.DataFrame]对象, 索引是行情字段(open/close/…), 每个[pandas.DataFrame]的行索引是[datetime.datetime]对象, 列索引是股票代号. 比如get_price(['000300.XSHG', '000001.XSHE'])['open'][:2]返回:
参数表格:
| --- | 000300.XSHG | 000001.XSHE |
| --- | --- | --- |
| 2015-01-05 | 3566.09 | 13.21 |
| 2015-01-06 | 3608.43 | 13.09 |

#### 返回值

end_date: 格式同上, 结束时间, 默认是'2015-12-31', 包含此日期. .

#### 示例

```python
# 获取一支股票
df = get_price('000001.XSHE') # 获取000001.XSHE的2015年的按天数据
df = get_price('000001.XSHE', start_date='2015-01-01', end_date='2015-01-31 23:00:00', frequency='1m', fields=['open', 'close']) # 获得000001.XSHG的2015年01月的分钟数据, 只获取open+close字段
df = get_price('000001.XSHE', count = 2, end_date='2015-01-31', frequency='daily', fields=['open', 'close']) # 获取获得000001.XSHG在2015年01月31日前2个交易日的数据
df = get_price('000001.XSHE', start_date='2015-12-01 14:00:00', end_date='2015-12-02 12:00:00', frequency='1m') # 获得000001.XSHG的2015年12月1号14:00-2015年12月2日12:00的分钟数据

# 获取多只股票
panel =  get_price(get_index_stocks('000903.XSHG')) # 获取中证100的所有成分股的2015年的天数据, 返回一个[pandas.Panel]
df_open = panel['open']  # 获取开盘价的[pandas.DataFrame],  行索引是[datetime.datetime]对象, 列索引是股票代号
df_volume = panel['volume']  # 获取交易量的[pandas.DataFrame]

df_open['000001.XSHE'] # 获取平安银行的2015年每天的开盘价数据
```


### history

查看历史的行情数据。

#### 参数

- count: 数量, 返回的结果集的行数
- unit: 单位时间长度, 几天或者几分钟, 现在支持'Xd','Xm', X是一个正整数, 分别表示X天和X分钟(不论是按天还是按分钟回测都能拿到这两种单位的数据), 注意, 当X > 1时, field只支持['open', 'close', 'high', 'low', 'volume', 'money']这几个标准字段.
- field: 要获取的数据类型, 支持SecurityUnitData里面的所有基本属性,，包含：['open', ' close', 'low', 'high', 'volume', 'money', 'factor', 'high_limit',' low_limit', 'avg', ' pre_close', 'paused']
- security_list:
- 要获取数据的股票列表
- None 表示查询 context.universe 中所有股票的数据，context.universe 需要使用set_universe进行设定，形如：set_universe(['000001.XSHE', '600000.XSHG'])。
- df: 若是True, 返回[pandas.DataFrame], 否则返回一个dict, 具体请看下面的返回值介绍. 默认是True. 我们之所以增加df参数, 是因为[pandas.DataFrame]创建和操作速度太慢, 很多情况并不需要使用它. 为了保持向上兼容, df默认是True, 但是如果你的回测速度很慢, 请考虑把df设成False.
- skip_paused: 是否跳过不交易日期(包括停牌, 未上市或者退市后的日期). 如果不跳过, 停牌时会使用停牌前的数据填充(具体请看SecurityUnitData的paused属性), 上市前或者退市后数据都为 nan, 但要注意: 默认为 False 如果跳过, 则行索引不再是日期, 因为不同股票的实际交易日期可能不一样
- fq: 复权选项(对股票/基金的价格字段、成交量字段及factor字段生效) : 'pre': 前复权(根据'use_real_price'选项不同含义会有所不同, 参见[set_option]), 默认是前复权 None: 不复权, 返回实际价格 'post': 后复权
- 默认为 False
- 如果跳过, 则行索引不再是日期, 因为不同股票的实际交易日期可能不一样
- 'pre': 前复权(根据'use_real_price'选项不同含义会有所不同, 参见[set_option]), 默认是前复权
- None: 不复权, 返回实际价格
- 'post': 后复权

#### 返回值

关于numpy和pandas, 请看下面的第三方库介绍

#### 示例

```python
h = history(5, security_list=['000001.XSHE', '000002.XSHE'])
h['000001.XSHE'] #000001(平安银行)过去5天的每天的平均价, 一个pd.Series对象, index是datatime
h['000001.XSHE'][-1] #000001(平安银行)昨天(数组最后一项)的平均价
h.iloc[-1] #所有股票在昨天的平均价, 一个pd.Series对象, index是股票代号
h.iloc[-1]['000001.XSHE'] #000001(平安银行)昨天(数组最后一项)的平均价
h.mean() # 取得每一列的平均值
```
```python
## set_universe 之后可以，调用 history 可以不用指定 security_list
set_universe(['000001.XSHE']) # 设定universe
history(5) # 获取universe中股票的过去5天(不包含今天)的每天的平均价
history(5, '1m') # 获取universe中股票的过去5分钟(不包含当前分钟)的每分钟的平均价
history(5, '1m', 'price') # 获取universe中股票的过去5分钟(不包含当前分钟)的每分钟的平均价
history(5, '1m', 'volume') # 获取universe中股票的过去5分钟(不包含当前分钟)的每分钟的交易额
history(5, '1m', 'price', ['000001.XSHE']) # 获取平安银行的过去5分钟(不包含当前分钟)的每分钟的平均价
```
```python
h = history(5, security_list=['000001.XSHE', '000002.XSHE'], df=False)
h['000001.XSHE'] #h 是一个 dict，获取 h 中 000001.XSHE 对应的值。
h['000001.XSHE'][0] #返回000001.XSHE第五天的数据
h['000001.XSHE'][-1] #返回000001.XSHE最新一日的数据
h['000001.XSHE'].sum() #对返回的五日数据求和
h['000001.XSHE'].mean() # 对返回的五日数据求平均
# 因为h本身是一个dict, 下列panda.DataFrame的特性将不可用:
# h.illoc[-1]
# h.sum()
```


### attribute_history

df: 若是True, 返回[pandas.DataFrame], 否则返回一个dict, 具体请看下面的返回值介绍. 默认是True.我们之所以增加df参数, 是因为[pandas.DataFrame]创建和操作速度太慢, 很多情况并不需要使用它. 为了保持向上兼容, df默认是True, 但是如果你的回测速度很慢, 请考虑把df设成False.

#### 参数

- security: 股票代码
- count: 数量, 返回的结果集的行数
- unit: 单位时间长度, 几天或者几分钟, 现在支持 'Xd', 'Xm', X是一个正整数, 分别表示X天和X分钟(不论是按天还是按分钟回测都能拿到这两种单位的数据), 注意, 当 X > 1 时, field 只支持 ['open', 'close', 'high', 'low', 'volume', 'money'] 这几个标准字段.
- fields: 股票属性的list, 支持SecurityUnitData里面的所有基本属性，包含：['open', ' close', 'low', 'high', 'volume', 'money', 'factor', 'high_limit',' low_limit', 'avg', ' pre_close', 'paused']
- skip_paused: 是否跳过不交易日期(包括停牌, 未上市或者退市后的日期). 如果不跳过, 停牌时会使用停牌前的数据填充(具体请看[SecurityUnitData]的paused属性), 上市前或者退市后数据都为 nan, 默认是True
- df: 若是True, 返回[pandas.DataFrame], 否则返回一个dict, 具体请看下面的返回值介绍. 默认是True.我们之所以增加df参数, 是因为[pandas.DataFrame]创建和操作速度太慢, 很多情况并不需要使用它. 为了保持向上兼容, df默认是True, 但是如果你的回测速度很慢, 请考虑把df设成False.
- fq: 复权选项(对股票/基金的价格字段、成交量字段及factor字段生效) : 'pre': 前复权(根据'use_real_price'选项不同含义会有所不同, 参见[set_option]), 默认是前复权 None: 不复权, 返回实际价格 'post': 后复权

#### 返回值

df=False: dict, key是fields中的属性, value是一个numpy数组[numpy.ndarray], 对应上面的DataFrame的每一列, 例如attribute_history('000300.XSHG', 2, df=False)将返回:

#### 示例

```python
stock = '000001.XSHE'
h = attribute_history(stock, 5, '1d', ('open','close', 'volume', 'factor')) # 取得000001(平安银行)过去5天的每天的开盘价, 收盘价, 交易量, 复权因子
# 不管df等于True还是False, 下列用法都是可以的
h['open'] #过去5天的每天的开盘价, 一个pd.Series对象, index是datatime
h['close'][-1] #昨天的收盘价
h['open'].mean()

# 下面的pandas.DataFrame的特性, df=False时将不可用
# 行的索引可以是整数, 也可以是日期的各种形式:
h['open']['2015-01-05']
h['open'][datetime.date(2015, 1, 5)]
h['open'][datetime.datetime(2015, 1, 5)]

# 按行取数据
h.iloc[-1] #昨天的开盘价和收盘价, 一个pd.Series对象, index是字符串:'open'/'close'
h.iloc[-1]['open'] #昨天的开盘价
h.loc['2015-01-05']['open']

# 高级运算
h = h[h['volume'] > 1000000] # 只保留交易量>1000000股的行
h['open'] = h['open']/h['factor'] #让open列都跟factor列相除, 把价格都转化成原始价格
h['close'] = h['close']/h['factor']
```


### get_bars

获取各种时间周期的 bar 数据， bar 的分割方式与主流股票软件相同， 而且支持返回当前时刻所在 bar 的数据； get_bars 开盘时取的bar高开低收都是当天的开盘价，成交量成交额为0； get_bars 没有跳过停牌选项，所获取的数据都是不包含停牌的数据，如果bar个数少于count个，则返回实际个数，并不会填充。 更详细的get_bars解释，【API解析】get_bars 定义和逻辑

#### 参数

- security: 标的代码或包含交易代码的列表,支持一个或多个标的，多个标的用list或tuple。
- count: 大于0的整数，表示获取bar的个数。如果行情数据的bar不足count个，返回的长度则小于count个数。
- unit: bar的时间单位, 支持标准bar和非标准bar 当unit为'1m', '5m', '15m', '30m', '60m', '120m', '1d', '1w'(一周), '1M'（一月）标准bar时，bar的分割方式与主流股票软件类似，期货的bar各平台也许稍微有差异，我们与文华接近； 当unit为非上述标准bar时('xm', 例如'3m')，只支持分钟级别的，x需要小于240，以每天的开盘为起始点，每x分钟为一条bar；
- fields: 获取数据的字段， 支持如下值：'date', 'open', 'close', 'high', 'low', 'volume', 'money', 'open_interest'(持仓量，是期货和期权特有的字段), 'factor'(后复权因子)
- include_now: 取值True 或者False。 表示是否包含当前bar, 比如策略时间是9:33，unit参数为5m， 如果 include_now=True,则返回9:30-9:33这个分钟 bar。
- end_dt：查询的截止时间，支持的类型为datetime.datetime或None或str。默认值为None 在回测/模拟环境下默认为context.current_dt 在投资研究环境下默认为datetime.now() 由于bar的最小单位是一分钟，所以end_dt的秒和毫秒没有什么意义，会被替换为0，例如：end_dt=datetime.datetime(2019, 11, 22, 9, 35, 23) 和 end_dt=datetime.datetime(2019, 11, 22, 9, 35, 00) 是一样的
- fq_ref_date：复权基准日期，支持的类型为datetime.datetime或None,为None时为不复权数据。 投资研究环境中默认为 datetime.date.today() 回测/模拟环境中默认为 context.current_dt.date() 如果用户输入 fq_ref_date = None, 则获取到的是不复权的数据 如果用户想获取后复权的数据，可以将fq_ref_date 指定为一个很早的日期，比如 datetime.date(2000, 1, 1) 定点复权，以某一天价格点位为参照物，进行的前复权或后复权。设置为datetime.datetime.now()即返回前复权数据 ; 设置为context.current_dt返回动态复权数据，更多关于动态复权解释 对股票/基金的价格字段、成交量字段生效 ,factor字段不受影响,只返回后复权因子
- df:是否返回pandas.DataFrame对象，默认为False，返回的是numpy.ndarray对象
- 在回测/模拟环境下默认为context.current_dt
- 在投资研究环境下默认为datetime.now()
- 由于bar的最小单位是一分钟，所以end_dt的秒和毫秒没有什么意义，会被替换为0，例如：end_dt=datetime.datetime(2019, 11, 22, 9, 35, 23) 和 end_dt=datetime.datetime(2019, 11, 22, 9, 35, 00) 是一样的
- 投资研究环境中默认为 datetime.date.today()
- 回测/模拟环境中默认为 context.current_dt.date()
- 如果用户输入 fq_ref_date = None, 则获取到的是不复权的数据
- 如果用户想获取后复权的数据，可以将fq_ref_date 指定为一个很早的日期，比如 datetime.date(2000, 1, 1)
- 定点复权，以某一天价格点位为参照物，进行的前复权或后复权。设置为datetime.datetime.now()即返回前复权数据 ; 设置为context.current_dt返回动态复权数据，更多关于动态复权解释
- 对股票/基金的价格字段、成交量字段生效 ,factor字段不受影响,只返回后复权因子

#### 示例

```python
get_bars(["ER8888.XZCE", "AP1905.XZCE"], end_dt=datetime.datetime.now(), count=3,include_now=False)


array = get_bars('000001.XSHG', 5, unit='1d',fields=['open','close'],include_now=False)
array['close']

# 设置复权基准日为 2018-01-05 , 取得的最近5条包括 end_dt 的天数据
get_bars('600507.XSHG',5,unit='1d', fields=('date','open', 'high', 'low', 'close'),
            include_now=True, end_dt='2018-01-05 11:00:00', fq_ref_date=datetime.date(2018,1,5))

# 取得距离 2018-01-05 最近五周不包括这一周的 不复权的周数据
get_bars('600507.XSHG',5,unit='1w', fields=('date','open', 'high', 'low', 'close'),
            include_now=False, end_dt='2018-01-05', fq_ref_date=None)

# 取得最近五个月不包括这一月的 前复权数据(和行情软件上看到的前复权数据一致)
now  =  datetime.datetime.now().date()
get_bars('600507.XSHG',5,unit='1M', fields=('date','open', 'high', 'low', 'close'),
            include_now=False, end_dt='2018-01-05', fq_ref_date=now)

# 取2019-03-04平安银行的不复权收盘价（end_dt如果输入2019-03-04，默认2019-03-04 00:00:00）
array = get_bars('000001.XSHE', count=1, unit='1d',
                 fields=['date', 'close'],
                 include_now=True, end_dt='2019-03-04 15:30:00', fq_ref_date=None)
print(array[0][1])
```


### get_current_tick♠


### get_ticks

df为False 返回numpy.ndarray格式的数据。ndarray打印输出没有附带字段名，但您仍然可以通过array[field]的形式获取对应字段的数据。


### get_current_data ♠

获取当前单位时间（当天/当前分钟）的涨跌停价, 是否停牌，当天的开盘价等。

#### 参数

- 现在不需要传入, 即使传入了, 返回的 dict 也是空的, dict 的 value 会按需获取.

#### 返回值

一个dict, 其中 key 是股票代码, value 是拥有如下属性的对象

#### 示例

```python
def handle_data(context, data):
    current_data = get_current_data() 
    print(current_data) 
    print(current_data['000001.XSHE'].last_price)
    print(current_data['000001.XSHE'].paused)
    print(current_data['000001.XSHE'].day_open)
```

#### 注意事项

- 为了加速, 返回的 dict 里面的数据是按需获取的, dict 初始是空的, 当你使用 current_data = get_current_data(); current_data[security]时(假设 current_data 是返回的 dict), 该 security 的数据才会被获取.
- 返回的结果只在当天有效, 请不要存起来到隔天再用
- 该函数仅仅限在要获取数据的标的在交易时段时调用


### get_extras

得到多只标的在一段时间的如下额外的数据:

#### 参数

- info: ['is_st', 'acc_net_value', 'unit_net_value', 'futures_sett_price', 'futures_positions', 'adj_net_value'] 中的一个
- security_list: 股票列表
- start_date/end_date: 开始结束日期, 同 get_price
- df: 返回[pandas.DataFrame]对象还是一个dict, 同 [history]
- count: 数量, 与 start_date 二选一, 不可同时使用, 必须大于 0. 表示取 end_date 往前的 count 个交易日的数据

#### 返回值

get_extras('is_st', ['000001.XSHE', '000018.XSHE'], start_date='2013-12-01', end_date='2013-12-03')返回:

#### 示例

```python
info = 'acc_net_value'
security_list = ['519671.OF', '110003.OF']
df = get_extras(info, security_list, start_date='2019-05-10', end_date='2019-05-15')
print(df)
```


### get_all_factors

#### 参数

- 无

#### 返回值

pandas.DataFrame，包含因子代码、因子名称、因子分类

#### 示例

```python
from jqfactor import get_all_factors 
print(get_all_factors()) 

# 输出

index                  factor                        factor_intro      category  \
0                      administration_expense_ttm          管理费用TTM   basics   
1                       asset_impairment_loss_ttm        资产减值损失TTM   basics   
2                                            EBIT            息税前利润   basics   
3                                          EBITDA        息税折旧摊销前利润   basics   
4                           financial_expense_ttm          财务费用TTM   basics   
5          goods_sale_and_service_render_cash_ttm    销售商品提供劳务收到的现金   basics    
......
```


### get_factor_values

获取质量因子、基础因子、情绪因子、成长因子、风险因子、每股因子等数百个因子数据，详细的因子列表请参考因子库

#### 参数

- securities:股票池，单只股票（字符串）或一个股票列表
- factors: 因子名称，单个因子（字符串）或一个因子列表
- start_date:开始日期，字符串或 datetime 对象，与 coun t参数二选一
- end_date: 结束日期， 字符串或 datetime 对象，可以与 start_date 或 count 配合使用
- count: 截止 end_date 之前交易日的数量（含 end_date 当日），与 start_date 参数二选一


### get_factor_kanban_values

#### 参数

- universe：股票池 'hs300': 沪深300 'zz500': 中证500 'zz800': 中证800 'zz1000': 中证1000 'zzqz': 中证全指
- bt_cycle：测试周期 'month_3'：近三个月 'year_1'：近一年 year_3'：近三年 year_10'：近十年
- model：组合构建模型 'long_only'：纯多头组合 'long_short'：多空组合
- category：分类 'quality': 质量类 'basics': 基础类 'emotion': 情绪类 'growth': 成长类 'risk': 风险类 'pershare': 每股类 'style': 风险因子 - 风格因子 'technical': 技术类 'momentum': 动量类
- skip_paused: 过滤涨停及停牌股 False: 否 True: 是
- commision_slippage: 手续费及滑点 0: 无 1: 3‱佣金+1‰印花税+无滑点 2: 3‱佣金+1‰印花税+1‰滑点
- 'hs300': 沪深300
- 'zz500': 中证500
- 'zz800': 中证800
- 'zz1000': 中证1000
- 'zzqz': 中证全指
- 'month_3'：近三个月
- 'year_1'：近一年
- year_3'：近三年
- year_10'：近十年
- 'long_only'：纯多头组合
- 'long_short'：多空组合
- 'quality': 质量类
- 'basics': 基础类
- 'emotion': 情绪类
- 'growth': 成长类
- 'risk': 风险类
- 'pershare': 每股类
- 'style': 风险因子 - 风格因子
- 'technical': 技术类
- 'momentum': 动量类
- False: 否
- True: 是
- 0: 无
- 1: 3‱佣金+1‰印花税+无滑点
- 2: 3‱佣金+1‰印花税+1‰滑点

#### 返回值

二、long_short - 多空组合


### get_fundamentals

查询财务数据，详细的财务数据表及字段描述请点击财务数据文档查看，Query 对象的使用方法请参考Query的简单教程

#### 参数

- query_object: 一个sqlalchemy.orm.query.Query对象, 可以通过全局的 query 函数获取 Query 对象,Query对象的简单使用教程
- date: 查询日期, 一个字符串(格式类似'2015-10-15')或者[datetime.date]/[datetime.datetime]对象, 可以是None, 使用默认日期. 这个默认日期在回测和研究模块上有点差别:
- 回测模块: 默认值会随着回测日期变化而变化, 等于 context.current_dt 的前一天(实际生活中我们只能看到前一天的财报和市值数据, 所以要用前一天)
- 研究模块: 使用平台财务数据的最新日期, 一般是昨天.
- statDate: 财报统计的季度或者年份, 一个字符串, 有两种格式:
- 季度: 格式是: 年 + 'q' + 季度序号, 例如: '2015q1', '2013q4'.
- 年份: 格式就是年份的数字, 例如: '2015', '2016'.

#### 返回值

一个 [pandas.DataFrame], 每一行对应数据库的每一行(可能是几个表的联合查询结果的一行), 列索引是你查询的所有字段 注意：

#### 示例

```python
# 查询'000001.XSHE'的所有市值数据, 时间是2015-10-15
q = query(
    valuation
).filter(
    valuation.code == '000001.XSHE'
)
df = get_fundamentals(q, '2015-10-15')
# 打印出总市值
log.info(df['market_cap'][0])
```
```python
# 获取多只股票在某一日期的市值, 利润
df = get_fundamentals(query(
        valuation, income
    ).filter(
        # 这里不能使用 in 操作, 要使用in_()函数
        valuation.code.in_(['000001.XSHE', '600000.XSHG'])
    ), date='2015-10-15')
```
```python
# 选出所有的总市值大于1000亿元, 市盈率小于10, 营业总收入大于200亿元的股票
df = get_fundamentals(query(
        valuation.code, valuation.market_cap, valuation.pe_ratio, income.total_operating_revenue
    ).filter(
        valuation.market_cap > 1000,
        valuation.pe_ratio < 10,
        income.total_operating_revenue > 2e10
    ).order_by(
        # 按市值降序排列
        valuation.market_cap.desc()
    ).limit(
        # 最多返回100个
        100
    ), date='2015-10-15')
```
```python
# 使用 or_ 函数: 查询总市值大于1000亿元 **或者** 市盈率小于10的股票
from sqlalchemy.sql.expression import or_
get_fundamentals(query(
        valuation.code
    ).filter(
        or_(
            valuation.market_cap > 1000,
            valuation.pe_ratio < 10
        )
    ))
```
```python
# 查询平安银行2014年四个季度的季报, 放到数组中
q = query(
        income.statDate,
        income.code,
        income.basic_eps,
        balance.cash_equivalents,
        cash_flow.goods_sale_and_service_render_cash
    ).filter(
        income.code == '000001.XSHE',
    )

rets = [get_fundamentals(q, statDate='2014q'+str(i)) for i in range(1, 5)]
```
```python
# 查询平安银行2014年的年报
q = query(
        income.statDate,
        income.code,
        income.basic_eps,
        cash_flow.goods_sale_and_service_render_cash
    ).filter(
        income.code == '000001.XSHE',
    )

ret = get_fundamentals(q, statDate='2014')
```


### get_fundamentals_continuously

查询多日财务数据，详细的财务数据表及字段描述请点击财务数据文档查看，Query 对象的使用方法请参考Query的简单教程

#### 参数

- query_object: 一个sqlalchemy.orm.query.Query对象, 可以通过全局的 query 函数获取 Query 对象,Query对象的简单使用教程
- end_date: 查询日期, 一个字符串(格式类似'2015-10-15')或者[datetime.date]/[datetime.datetime]对象, 可以是None, 使用默认日期. 这个默认日期在回测和研究模块上有点差别:
- 回测模块: 默认值会随着回测日期变化而变化, 等于 context.current_dt 的前一天(实际生活中我们只能看到前一天的财报和市值数据, 所以要用前一天)
- 研究模块: 使用平台财务数据的最新日期, 一般是昨天.
- count: 获取 end_date 前 count 个日期的数据
- panel：在pandas 0.24版后，panel被彻底移除。获取多标的数据时建议设置panel为False，返回等效的dataframe

#### 示例

```python
>>> q = query(valuation.turnover_ratio,
              valuation.market_cap,
              indicator.eps
            ).filter(valuation.code.in_(['000001.XSHE', '600000.XSHG']))

>>> panel = get_fundamentals_continuously(q, end_date='2018-01-01', count=5)

>>> panel 

\<class 'pandas.core.panel.Panel'\>
Dimensions: 3 (items) x 5 (major_axis) x 2 (minor_axis)
Items axis: turnover_ratio to eps
Major_axis axis: 2017-12-25 to 2017-12-29
Minor_axis axis: 000001.XSHE to 600000.XSHG

>>> panel.minor_xs('600000.XSHG')

turnover_ratio  market_cap  eps
day         
2017-12-25  0.0687  3695.4270   0.48
2017-12-26  0.0542  3710.1030   0.48
2017-12-27  0.1165  3704.2324   0.48
2017-12-28  0.0849  3680.7510   0.48
2017-12-29  0.0582  3695.4270   0.48


>>> panel.major_xs('2017-12-25')

turnover_ratio  market_cap  eps
code            
000001.XSHE 0.9372  2275.0796   0.38
600000.XSHG 0.0687  3695.4270   0.48

>>> panel.xs('turnover_ratio',axis=0)
# axis=0 表示 items axis; axis=1 表示 major axis; axis=2 表示 minor axis

code    000001.XSHE 600000.XSHG
day     
2017-12-25  0.9372  0.0687
2017-12-26  0.6642  0.0542
2017-12-27  0.8078  0.1165
2017-12-28  0.9180  0.0849
2017-12-29  0.5810  0.0582
```


### finance.run_query

查询深沪港通、股东信息、公司概况等数据，详细的数据字段描述请点击市场通（沪港通深港通和港股通）查看

#### 参数

- query_object: 一个sqlalchemy.orm.query.Query对象, 可以通过全局的query函数获取Query对象。

#### 返回值

注意

#### 示例

```python
# 查询万科 AH 股价格的前10条数据
q=query(finance.STK_AH_PRICE_COMP
  ).filter(
        finance.STK_AH_PRICE_COMP.a_code=='000002.XSHE'
  ).order_by(
        finance.STK_AH_PRICE_COMP.day
  ).limit(10)
df=finance.run_query(q)
```
```python
#指定查询对象为恒瑞医药（600276.XSHG)的十大股东情况，限定返回条数为10条
q=query(finance.STK_SHAREHOLDER_TOP10
  ).filter(
        finance.STK_SHAREHOLDER_TOP10.code=='600276.XSHG',
        finance.STK_SHAREHOLDER_TOP10.pub_date>'2015-01-01'
  ).limit(10)
df=finance.run_query(q)
```


### macro.run_query

查询宏观经济数据，详细的数据字段描述请点击宏观经济数据查看

#### 参数

- query_object: 一个sqlalchemy.orm.query.Query对象, 可以通过全局的query函数获取Query对象。

#### 返回值

注意

#### 示例

```python
# 查询分地区农林牧渔业总产值表(季度累计) 的前10条数据
q = query(macro.MAC_INDUSTRY_AREA_AGR_OUTPUT_VALUE_QUARTER
    ).limit(10)
df = macro.run_query(q)
```
```python
# 查询2014年的分地区农林牧渔业总产值表(年度)
q = query(macro.MAC_INDUSTRY_AREA_AGR_OUTPUT_VALUE_YEAR
        ).filter(macro.MAC_INDUSTRY_AREA_AGR_OUTPUT_VALUE_YEAR.stat_year=='2014')
df = macro.run_query(q)
```


### get_billboard_list

获取指定日期区间内的龙虎榜数据

#### 参数

- stock_list: 一个股票代码的 list。 当值为 None 时， 返回指定日期的所有股票。
- start_date:开始日期
- end_date: 结束日期
- count: 交易日数量， 可以与 end_date 同时使用， 表示获取 end_date 前 count 个交易日的数据(含 end_date 当日)

#### 返回值

pandas.DataFrame， 各 column 的含义如下:

#### 示例

```python
# 在策略中获取前一日的龙虎榜数据
get_billboard_list(stock_list=None, end_date = context.previous_date, count =1)
```


### get_index_stocks

获取一个指数给定日期在平台可交易的成分股列表，请点击指数列表查看指数信息

#### 参数

- index_symbol: 指数代码
- date: 查询日期, 一个字符串(格式类似'2015-10-15')或者datetime.date/datetime.datetime对象, 可以是None, 使用默认日期. 这个默认日期在回测和研究模块上有点差别: 回测模块: 默认值会随着回测日期变化而变化, 等于context.current_dt 研究模块: 默认是今天
- 回测模块: 默认值会随着回测日期变化而变化, 等于context.current_dt
- 研究模块: 默认是今天

#### 返回值

股票代码的list

#### 示例

```python
# 获取所有沪深300的股票
stocks = get_index_stocks('000300.XSHG')
log.info(stocks)
```


### get_index_weights

#### 参数

- index_id: 必选参数，代表指数的标准形式代码， 形式：指数代码.交易所代码，例如"000001.XSHG"。若代码格式错误或传入无效的指数代码，报错。
- date: 可选参数， 查询权重信息的日期，形式："%Y-%m-%d"，例如"2018-05-03"，除此之外其他日期格式报错。当date为None，在回测、模拟环境中，默认为context.current_dt.date()；在研究环境中，默认为datetime.now().date()。

#### 示例

```python
>>> get_index_weights(index_id="000001.XSHG", date="2018-05-09")


=========== ============ =========== ======
    code    display_name     date    weight
=========== ============ =========== ======
000002.XSHG 万科A         2018-04-27  1.43
000001.XSHG 平安银行       2018-04-27  0.93
=========== ============ =========== ======
```


### get_industry_stocks

获取在给定日期一个行业的所有股票，行业分类列表见数据页面-行业概念数据。

#### 参数

- industry_code: 行业编码
- date: 查询日期, 一个字符串(格式类似'2015-10-15')或者[datetime.date]/[datetime.datetime]对象, 可以是None, 使用默认日期. 这个默认日期在回测和研究模块上有点差别: 回测模块: 默认值会随着回测日期变化而变化, 等于context.current_dt 研究模块: 默认是今天
- 回测模块: 默认值会随着回测日期变化而变化, 等于context.current_dt
- 研究模块: 默认是今天

#### 返回值

股票代码的list

#### 示例

```python
# 获取计算机/互联网行业的成分股
stocks = get_industry_stocks('I64')
```


### get_concept_stocks

获取在给定日期一个概念板块的所有股票，概念板块分类列表见数据页面-行业概念数据。

#### 参数

- concept_code: 概念板块编码
- date: 查询日期, 一个字符串(格式类似'2015-10-15')或者[datetime.date]/[datetime.datetime]对象, 可以是None, 使用默认日期. 这个默认日期在回测和研究模块上有点差别: 回测模块: 默认值会随着回测日期变化而变化, 等于context.current_dt 研究模块: 默认是今天
- 回测模块: 默认值会随着回测日期变化而变化, 等于context.current_dt
- 研究模块: 默认是今天

#### 返回值

股票代码的list

#### 示例

```python
# 获取风电概念板块的成分股
stocks = get_concept_stocks('SC0084', date='2019-04-16')
print(stocks)
```

#### 注意事项

- 申万在2014年2月21做了调整，2014年2月21日有几个行业被剔除了，同时又增加了新的行业，2014年2月21日之后的行业是28个，之前是23个，历史上总共有34个。


### get_industries

按照行业分类获取行业列表。

#### 参数

- name: 行业代码， 取值如下： "sw_l1": 申万一级行业 "sw_l2": 申万二级行业 "sw_l3": 申万三级行业 "jq_l1": 聚宽一级行业 "jq_l2": 聚宽二级行业 "zjw": 证监会行业
- date: 获取数据的日期，默认为None，返回历史上所有行业；传入date，返回date当天存在的行业；研究和回测中返回结果相同；
- "sw_l1": 申万一级行业
- "sw_l2": 申万二级行业
- "sw_l3": 申万三级行业
- "jq_l1": 聚宽一级行业
- "jq_l2": 聚宽二级行业
- "zjw": 证监会行业

#### 返回值

pandas.DataFrame， 各 column 的含义如下:

#### 示例

```python
from jqdata import *
get_industries(name='zjw')
get_industries(name='zjw', date='2016-01-01')
```


### get_concepts

获取所有的概念板块列表，行业分类列表见数据页面-行业概念数据。

#### 返回值

pandas.DataFrame， 各 column 的含义如下:


### get_all_securities

获取平台支持的所有股票、基金、指数、期货、期权信息

#### 参数

- types: list: 用来过滤securities的类型, list元素可选: 'stock', 'fund', 'index', 'futures', 'options', 'etf', 'lof', 'fja', 'fjb', 'open_fund', 'bond_fund', 'stock_fund', 'QDII_fund'(QDII基金), 'money_market_fund', 'mixture_fund'。 types为空时返回所有股票, 不包括基金,指数和期货
- date: 日期, 一个字符串或者 datetime.datetime /datetime.date 对象, 用于获取某日期还在上市的股票信息. 默认值为 None, 表示获取所有日期的股票信息.建议使用时添加上指定date

#### 返回值

[pandas.DataFrame], 比如:get_all_securities()[:2]:

#### 示例

```python
def initialize(context):
    #获得所有股票列表
    log.info(get_all_securities())
    log.info(get_all_securities(['stock']))

    #将所有股票列表转换成数组
    stocks = list(get_all_securities(['stock']).index)

    #获得所有指数列表
    get_all_securities(['index'])

    #获得所有基金列表
    df = get_all_securities(['fund'])

    #获取所有期货列表
    get_all_securities(['futures'])

    #获取所有期货列表
    get_all_securities(['options'])

    #获得etf基金列表
    df = get_all_securities(['etf'])
    #获得lof基金列表
    df = get_all_securities(['lof'])
    #获得分级A基金列表
    df = get_all_securities(['fja'])
    #获得分级B基金列表
    df = get_all_securities(['fjb'])

    #获得2015年10月10日还在上市的所有股票列表
    get_all_securities(date='2015-10-10')
    #获得2015年10月10日还在上市的 etf 和 lof 基金列表
    get_all_securities(['etf', 'lof'], '2015-10-10')
```


### get_security_info

获取股票/基金/指数/期货的信息.

#### 参数

- code: 证券代码
- date：查询日期,默认为None，仅支持股票

#### 返回值

一个对象, 有如下属性:

#### 示例

```python
# 获取000001.XSHE的上市时间
start_date = get_security_info('000001.XSHE').start_date
print(start_date)
```


### get_industry

#### 参数

- security：标的代码。类型为字符串，形式如"000001.XSHE"；或为包含标的代码字符串的列表，形如["000001.XSHE", "000002.XSHE"]
- date：查询的日期。类型为字符串，形如"2018-06-01"或"2018-06-01 09:00:00"；或为datetime.datetime对象和datetime.date。注意传入对象的时分秒将被忽略。默认值为None，研究中默认值为当天，回测中默认值会随着回测日期变化而变化, 等于context.current_dt。

#### 返回值

一个dict， key是标的代码。

#### 示例

```python
>>> get_industry(security=['000001.XSHE','000002.XSHE'], date="2018-06-01")


{'000001.XSHE': {'jq_l1': {'industry_code': 'HY007', 'industry_name': '金融指数'},
                 'jq_l2': {'industry_code': 'HY493', 'industry_name': '多元化银行指数'},
                 'sw_l1': {'industry_code': '801780', 'industry_name': '银行I'},
                 'sw_l2': {'industry_code': '801192', 'industry_name': '银行II'},
                 'sw_l3': {'industry_code': '851911', 'industry_name': '银行III'},
                 'zjw': {'industry_code': 'J66', 'industry_name': '货币金融服务'}
                },
 '000002.XSHE': {'jq_l1': {'industry_code': 'HY011', 'industry_name': '房地产指数'},
                 'jq_l2': {'industry_code': 'HY509', 'industry_name': '房地产开发指数'},
                 'sw_l1': {'industry_code': '801180', 'industry_name': '房地产I'},
                 'sw_l2': {'industry_code': '801181', 'industry_name': '房地产开发II'},
                 'sw_l3': {'industry_code': '851811', 'industry_name': '房地产开发III'},
                 'zjw': {'industry_code': 'K70', 'industry_name': '房地产业'}
                }
}
```


### get_all_trade_days

获取所有交易日, 不需要传入参数, 返回一个包含所有交易日的 numpy.ndarray, 每个元素为一个datetime.date类型.


### get_trade_days

获取指定日期范围内的所有交易日, 返回一个包含datetime.date object的列表, 包含指定的 start_date 和 end_date, 默认返回至 datetime.date.today() 的所有交易日

#### 参数

- start_date: 开始日期, 与 count 二选一, 不可同时使用. str/datetime.date/datetime.datetime 对象
- end_date: 结束日期, str/datetime.date/datetime.datetime 对象, 默认为 datetime.date.today()
- count: 数量, 与 start_date 二选一, 不可同时使用, 必须大于 0. 表示取 end_date 往前的 count 个交易日，包含 end_date 当天。


### get_money_flow

获取一只或者多只股票在一个时间段内的资金流向数据，仅包含股票数据，不可用于获取期货数据; 提供2010年至今的数据，数据频率为天; 净额 : 为正是资金流入, 为负为资金流出;

#### 参数

- security_list: 一只股票代码或者一个股票代码的 list
- start_date: 开始日期, 与 count 二选一, 不可同时使用, 一个字符串或者 [datetime.datetime]/[datetime.date] 对象, 默认为平台提供的数据的最早日期
- end_date: 结束日期, 一个字符串或者 datetime.date/datetime.datetime 对象, 默认为 datetime.date.today()
- count: 数量, 与 start_date 二选一，不可同时使用, 必须大于 0. 表示返回 end_date 之前 count 个交易日的数据, 包含 end_date
- fields: 字段名或者 list, 可选. 默认为 None, 表示取全部字段, 各字段含义如下：
参数表格:
| 字段名 | 含义 | 备注 |
| --- | --- | --- |
| date | 日期 | --- |
| sec_code | 股票代码 | --- |
| change_pct | 涨跌幅(%) | --- |
| net_amount_main | 主力净额(万) | 主力净额 = 超大单净额 + 大单净额 |
| net_pct_main | 主力净占比(%) | 主力净占比 = 主力净额 / 成交额 |
| net_amount_xl | 超大单净额(万) | 超大单：大于等于50万股或者100万元的成交单 |
| net_pct_xl | 超大单净占比(%) | 超大单净占比 = 超大单净额 / 成交额 |
| net_amount_l | 大单净额(万) | 大单：大于等于10万股或者20万元且小于50万股或者100万元的成交单 |
| net_pct_l | 大单净占比(%) | 大单净占比 = 大单净额 / 成交额 |
| net_amount_m | 中单净额(万) | 中单：大于等于2万股或者4万元且小于10万股或者20万元的成交单 |
| net_pct_m | 中单净占比(%) | 中单净占比 = 中单净额 / 成交额 |
| net_amount_s | 小单净额(万) | 小单：小于2万股或者4万元的成交单 |
| net_pct_s | 小单净占比(%) | 小单净占比 = 小单净额 / 成交额 |

#### 返回值

返回一个 pandas.DataFrame 对象，默认的列索引为取得的全部字段. 如果给定了 fields 参数, 则列索引与给定的 fields 对应.

#### 示例

```python
from jqdata import *

# 获取一只股票在一个时间段内的资金流量数据
get_money_flow('000001.XSHE', '2016-02-01', '2016-02-04')
get_money_flow('000001.XSHE', '2015-10-01', '2015-12-30', fields="change_pct")
get_money_flow(['000001.XSHE'], '2010-01-01', '2010-01-30', ["date", "sec_code", "change_pct", "net_amount_main", "net_pct_l", "net_amount_m"])

# — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — —

# 获取多只股票在一个时间段内的资金流向数据
get_money_flow(['000001.XSHE', '000040.XSHE', '000099.XSHE'], '2010-01-01', '2010-01-30')
# 获取多只股票在某一天的资金流向数据
get_money_flow(['000001.XSHE', '000040.XSHE', '000099.XSHE'], '2016-04-01', '2016-04-01')

# — — — — — — — — — — — — — — — — — — — — — — — — — — — — — — —

# 获取股票 000001.XSHE 在日期 2016-06-30 往前 20 个交易日的资金流量数据
get_money_flow('000001.XSHE', end_date="2016-06-30", count=20)
# 获取股票 000001.XSHE 往前 20 个交易日的资金流量数据
get_money_flow('000001.XSHE', count=20)
```

#### 注意事项

- 需要导入：from jqdata import *
- 在回测中，为避免未来函数，无法获取回测当前逻辑时间的那一条数据（所以有时会出现实际获取数据比count少一条的现象）


### get_concept

获取股票所属概念板块。返回一个dict，key为标的代码，value详见示例。

#### 示例

```python
dict1 = get_concept('000001.XSHE', date='2019-07-15')
print(dict1)
```


### get_call_auction

获取指定时间区间内交易日09:25的集合竞价数据，支持股票（2010年至今）、场内基金（2019年至今）、指数（2017年至今）和上交所ETF期权（2017年至今）的集合竞价数据，当日的集合竞价数据最晚于9:28分返回。

#### 参数

- security: 标的代码或者标的代码组成的列表,支持股票、指数、50ETF期权
- start_date: 开始日期，一个时间字符串, 比如"2019-01-01"
- end_date: 结束日期，一个时间字符, 比如"2019-02-01"
- fields: 选择要获取的行情字段(类似tick数据的每一个字段)，字段介绍如下: 字段名 说明 字段类型 time 时间 datetime current 当前价 float volume 累计成交量（股） float money 累计成交额 float b1_v~b5_v 五档买量 float b1_p~b5_p 五档买价 float a1_v~a5_v 五档卖量 float a1_p~a5_p 五档卖价 float
参数表格:
| 字段名 | 说明 | 字段类型 |
| --- | --- | --- |
| time | 时间 | datetime |
| current | 当前价 | float |
| volume | 累计成交量（股） | float |
| money | 累计成交额 | float |
| b1_v~b5_v | 五档买量 | float |
| b1_p~b5_p | 五档买价 | float |
| a1_v~a5_v | 五档卖量 | float |
| a1_p~a5_p | 五档卖价 | float |

#### 返回值

返回一个dataframe，索引为pandas默认的整数索引。

#### 示例

```python
from jqdata import *
d = get_call_auction(['000001.XSHE', '000002.XSHE'], start_date='2019-01-01', end_date='2019-10-10',fields=['time', 'current', 'a1_v', 'b1_v'])
print(d)
            code                time  current      a1_v      b1_v
0    000001.XSHE 2019-01-02 09:25:03   9.3900   13400.0  183300.0
1    000001.XSHE 2019-01-03 09:25:03   9.1800   99200.0   37200.0
2    000001.XSHE 2019-01-04 09:25:03   9.2400   47000.0   56500.0
3    000001.XSHE 2019-01-07 09:25:03   9.8400  186300.0   47300.0
..           ...                 ...      ...       ...       ...
352  000002.XSHE 2019-09-19 09:25:03  27.0500   32300.0   18200.0
353  000002.XSHE 2019-09-20 09:25:03  26.8900   17280.0     700.0
354  000002.XSHE 2019-09-23 09:25:03  26.4900  199614.0   32300.0
355  000002.XSHE 2019-09-24 09:25:03  26.2400     701.0    7300.0

[356 rows x 5 columns]
```
```python
from jqdata import *
#fields不填，默认获取全部字段数据
d = get_call_auction('000001.XSHE','2019-08-10','2019-08-20')
print(d)
          code                time  current  ...     a3_p   a4_p   a5_p
0  000001.XSHE 2019-08-12 09:25:03    14.61  ...    14.63  14.64  14.65
1  000001.XSHE 2019-08-13 09:25:03    15.00  ...    15.02  15.03  15.04
2  000001.XSHE 2019-08-14 09:25:03    15.14  ...    15.17  15.18  15.19
3  000001.XSHE 2019-08-15 09:25:03    14.64  ...    14.66  14.67  14.68
4  000001.XSHE 2019-08-16 09:25:03    15.09  ...    15.11  15.12  15.13
5  000001.XSHE 2019-08-19 09:25:03    14.91  ...    14.93  14.94  14.95
6  000001.XSHE 2019-08-20 09:25:03    14.92  ...    14.94  14.95  14.96

[7 rows x 25 columns]
```

#### 注意事项

- fields为None的时候，默认获取全部字段；
- start_date和end_date不能为None，否则将抛出异常；
- 为了防止返回数据量过大, 我们每次最多返回5000行；


### get_trade_day

获取指定时刻标的对应的交易日。返回一个dict，key为标的代码，value为标的在此时刻对应的交易日。


### get_history_fundamentals

获取多个季度/年度的三大财务报表和财务指标数据. 可指定单季度数据, 也可以指定年度数据。可以指定观察日期, 也可以指定最后一个报告期的结束日期


### get_valuation

获取多个标的在指定交易日范围内的市值表数据


### alpha101

根据 WorldQuant LLC 发表的论文 101 Formulaic Alphas 中给出的 101 个 Alphas 因子公式，我们将公式编写成了函数，方便大家使用。


### alpha191

根据国泰君安数量化专题研究报告 - 基于短周期价量特征的多因子选股体系给出了 191 个短周期交易型阿尔法因子，方便大家使用。


### technical_analysis

我们给出了公式的API、参数说明、返回值的结果及类型说明、备注（相较于上述三家结果及算法的比对）、用法注释及示例，旨在帮助您更方便、更快速的在策略研究中使用这些因子函数。


### neutralize

#### 参数

- data: pd.Series/pd.DataFrame , 待中性化的序列，序列的 index 为股票的 code
- how: str list 。 中性化使用的因子名称列表。默认为 ['jq_l1', 'market_cap'] 支持的内容包括： 财务数据：如 'market_cap', 'net_profit'等；也可以输入对数市值'ln_market_cap' 和 对数流通市值 'ln_circulating_market_cap'; 行业数据：可输入行业分类代码（如 'jq_l1', 'sw_l1'）或行业代码（如 'HY001'） 行业代码分类会被替换为行业代码，例如输入 how=['jq_l1'] 和 how=['HY001','HY002','HY003','HY004','HY005','HY006','HY007', 'HY008','HY009','HY010','HY011'] 是等价的 'jq_l1'： 聚宽一级行业 'jq_l2'： 聚宽二级行业 'sw_l1'： 申万一级行业 'sw_l2'： 申万二级行业 'sw_l3'： 申万三级行业 聚宽因子库因子名称，如 'operating_profit_ttm', 'VOL240' 风险因子：可以使用的风险因子包括： ['size', 'beta', 'momentum', 'residual_volatility', 'non_linear_size', 'book_to_price_ratio', 'liquidity', 'earnings_yield', 'growth', 'leverage']
- date: 日期格式 str 将用 date 这天的相关变量数据对 series 进行中性化；请注意date不要为实时数据中的天（例如设置date=datetime.date.today())，因为此时处理依赖的当天财务数据还没有更新，默认依赖数据为Nan；如果依赖数据为Nan , 直接忽略,返回原始数据, 不中性化；
- axis: 默认为 1。仅在 data 为 pd.DataFrame 时生效。 表示沿哪个方向做中性化，0 为对每列做中性化，1 为对每行做中性化
- fillna: 缺失值填充方式，默认为None，表示不填充。支持的值： 'jq_l1'： 聚宽一级行业 'jq_l2'： 聚宽二级行业 'sw_l1'： 申万一级行业 'sw_l2'： 申万二级行业 'sw_l3'： 申万三级行业 表示使用某行业分类的均值进行填充。
- add_constant: 中性化时是否添加常数项, 默认为 False
- 财务数据：如 'market_cap', 'net_profit'等；也可以输入对数市值'ln_market_cap' 和 对数流通市值 'ln_circulating_market_cap';
- 行业数据：可输入行业分类代码（如 'jq_l1', 'sw_l1'）或行业代码（如 'HY001'） 行业代码分类会被替换为行业代码，例如输入 how=['jq_l1'] 和 how=['HY001','HY002','HY003','HY004','HY005','HY006','HY007', 'HY008','HY009','HY010','HY011'] 是等价的 'jq_l1'： 聚宽一级行业 'jq_l2'： 聚宽二级行业 'sw_l1'： 申万一级行业 'sw_l2'： 申万二级行业 'sw_l3'： 申万三级行业
- 聚宽因子库因子名称，如 'operating_profit_ttm', 'VOL240'
- 风险因子：可以使用的风险因子包括： ['size', 'beta', 'momentum', 'residual_volatility', 'non_linear_size', 'book_to_price_ratio', 'liquidity', 'earnings_yield', 'growth', 'leverage']
- 'jq_l1'： 聚宽一级行业
- 'jq_l2'： 聚宽二级行业
- 'sw_l1'： 申万一级行业
- 'sw_l2'： 申万二级行业
- 'sw_l3'： 申万三级行业
- 'jq_l1'： 聚宽一级行业
- 'jq_l2'： 聚宽二级行业
- 'sw_l1'： 申万一级行业
- 'sw_l2'： 申万二级行业
- 'sw_l3'： 申万三级行业 表示使用某行业分类的均值进行填充。

#### 返回值

中性化后的因子数据

#### 示例

```python
# 导入需要的函数库
import pandas as pd
import numpy as np
from jqfactor import neutralize
# 生成数据
data = pd.DataFrame(np.random.rand(3,300), columns=get_index_stocks('000300.XSHG', date='2018-05-02'),index=['a', 'b', 'c'])
# 数据中性化
neutralize(data, how=['jq_l1', 'market_cap'], date='2018-05-02', axis=1)
```


### winsorize

#### 参数

- data: pd.Series/pd.DataFrame/np.array, 待缩尾的序列
- scale: 标准差倍数，与 range，qrange 三选一，不可同时使用。会将位于 [mu - scale * sigma, mu + scale * sigma] 边界之外的值替换为边界值
- range: 列表， 缩尾的上下边界。与 scale，qrange 三选一，不可同时使用。
- qrange: 列表，缩尾的上下分位数边界，值应在 0 到 1 之间，如 [0.05, 0.95]。与 scale，range 三选一，不可同时使用。
- inclusive: 是否将位于边界之外的值替换为边界值，默认为 True。如果为 True，则将边界之外的值替换为边界值，否则则替换为 np.nan
- inf2nan: 是否将 np.inf 和 -np.inf 替换成 np.nan，默认为 True如果为 True，在缩尾之前会先将 np.inf 和 -np.inf 替换成 np.nan，缩尾的时候不会考虑 np.nan，否则 inf 被认为是在上界之上，-inf 被认为在下界之下
- axis: 在 data 为 pd.DataFrame 时使用，沿哪个方向做标准化，默认为 1。 0 为对每列做缩尾，1 为对每行做缩尾。

#### 返回值

去极值处理之后的因子数据

#### 示例

```python
# 导入需要的函数库
import pandas as pd
import numpy as np
from jqfactor import winsorize
# 生成数据
data = pd.DataFrame(np.random.rand(3,300), columns=get_index_stocks('000300.XSHG', date='2018-05-02'),index=['a', 'b', 'c'])
# 数据去极值
winsorize(data, qrange=[0.05,0.93], inclusive=True, inf2nan=True, axis=1)
```


### winsorize_med

#### 参数

- data: pd.Series/pd.DataFrame/np.array, 待缩尾的序列
- scale: 倍数，默认为 1.0。会将位于 [med - scale * distance, med + scale * distance] 边界之外的值替换为边界值/np.nan
- inclusive bool 是否将位于边界之外的值替换为边界值，默认为 True。 如果为 True，则将边界之外的值替换为边界值，否则则替换为 np.nan
- inf2nan: 是否将 np.inf 和 -np.inf 替换成 np.nan，默认为 True。如果为 True，在缩尾之前会先将 np.inf 和 -np.inf 替换成 np.nan，缩尾的时候不会考虑 np.nan，否则 inf 被认为是在上界之上，-inf 被认为在下界之下
- axis: 在 data 为 pd.DataFrame 时使用，沿哪个方向做标准化，默认为 1。0 为对每列做缩尾，1 为对每行做缩尾

#### 返回值

中位数去极值之后的因子数据

#### 示例

```python
# 导入需要的函数库
import pandas as pd
import numpy as np
from jqfactor import winsorize_med
# 生成数据
data = pd.DataFrame(np.random.rand(3,300), columns=get_index_stocks('000300.XSHG', date='2018-05-02'),index=['a', 'b', 'c'])
# 数据中位数去极值
winsorize_med(data, scale=1, inclusive=True, inf2nan=True, axis=0)
```


### standardlize

#### 参数

- data: pd.Series/pd.DataFrame/np.array, 待标准化的序列
- inf2nan: 是否将 np.inf 和 -np.inf 替换成 np.nan。默认为 True
- axis=1: 在 data 为 pd.DataFrame 时使用，如果 series 为 pd.DataFrame，沿哪个方向做标准化。0 为对每列做标准化，1 为对每行做标准化

#### 返回值

标准化后的因子数据

#### 示例

```python
# 导入需要的函数库
import pandas as pd
import numpy as np
from jqfactor import standardlize
# 生成数据
data = pd.DataFrame(np.random.rand(3,300), columns=get_index_stocks('000300.XSHG', date='2018-05-02'),index=['a', 'b', 'c'])
# 数据标准化
standardlize(data, inf2nan=True, axis=0)
```


### 目标函数(target)

MinVariance(count=250) - 组合风险最小化（最小化组合方差）


### 限制函数(constraints)

WeightConstraint(low=0.0, high=1.0) - 组合总权重限制


### 边界函数(bounds)

Bound(low=0.0, high=1.0) - 每只标的的权重限制


### 示例代码


### order

买卖标的。调用成功后, 您将可以调用[get_open_orders]取得所有未完成的交易, 也可以调用[cancel_order]取消交易

#### 参数

- security: 标的代码
- amount: 交易数量, 正数表示买入, 负数表示卖出
- style: 参见OrderStyle, None代表MarketOrder
- side: 'long'/'short'，操作多单还是空单。默认为多单，股票、基金暂不支持开空单。
- pindex: 在使用set_subportfolios创建了多个仓位时，指定subportfolio 的序号, 从 0 开始, 比如 0 指定第一个 subportfolio, 1 指定第二个 subportfolio，默认为0。
- close_today: 平今字段，close_today: 平今字段，仅对上海国际能源中心，上海期货交易所，中金所生效，其他交易所将会报错（其他交易所没有区分平今与平昨，均按照先开先平的方法处理）。 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。
- 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓
- 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。
- close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。
- close_today = False, 优先平昨仓，昨仓不足部分平今仓

#### 返回值

Order对象或者None, 如果创建订单成功, 则Order对象, 失败则None

#### 示例

```python
#买入平安银行股票100股
order('000001.XSHE', 100) # 下一个市价单
order('000001.XSHE', 100, MarketOrderStyle()) # 下一个市价单, 功能同上(科创板市价单需要指定保护价)
order('688001.XSHG', 100, MarketOrderStyle(10)) #科创板设置保护价, 买入时成交价不得高于10元
order('000001.XSHE', 100, LimitOrderStyle(10.0)) # 以10块价格下一个限价单
```

#### 注意事项

:
- 因为下列原因, 有时候实际买入或者卖出的股票数量跟您设置的不一样，这个时候我们会在您的log中添加警告信息。
- 买入时会根据您当前的现金来限制您买入的数量
- 卖出时会根据您持有股票的数量来限制您卖出的数量
- 我们会遵守A股交易规则: 每次交易数量只能是100的整数倍, 但是卖光所有股票时不受这个限制(科创板200起可交易200以上的零散股)
- 根据交易所规则, 每天结束时会取消所有未完成交易


### order_target

买卖标的, 使最终标的的数量达到指定的amount，注意使用此接口下单时若指定的标的有未完成的订单，则先前未完成的订单将会被取消

#### 参数

- security: 标的代码
- amount: 期望的最终数量
- style: 参见OrderStyle, None代表MarketOrder
- side: 'long'/'short'，操作多单还是空单。默认为多单。默认为多单，股票、基金暂不支持开空单。
- pindex: 在使用set_subportfolios创建了多个仓位时，指定subportfolio 的序号, 从 0 开始, 比如 0为 指定第一个 subportfolio, 1 为指定第二个 subportfolio，默认为0。
- close_today: 平今字段，close_today: 平今字段，仅对上海国际能源中心，上海期货交易所，中金所生效，其他交易所将会报错（其他交易所没有区分平今与平昨，均按照先开先平的方法处理）。 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。
- 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓
- 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。
- close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。
- close_today = False, 优先平昨仓，昨仓不足部分平今仓

#### 返回值

Order对象或者None, 如果创建委托成功, 则Order对象, 失败则None

#### 示例

```python
# 卖出平安银行所有股票
order_target('000001.XSHE', 0)
# 买入平安银行所有股票到100股
order_target('000001.XSHE', 100)
order_target('688001.XSHG', 100, MarketOrderStyle(10)) #科创板设置保护价, 买入时成交价不得高于10
```


### order_value

买卖价值为value的标的。

#### 参数

- security: 股票名字
- value: 股票价值，value = 最新价 * 手数 * 保证金率（股票为1） * 乘数（股票为100）
- style: 参见OrderStyle, None代表MarketOrder
- side: 'long'/'short'，操作多单还是空单。默认为多单。默认为多单，股票、基金暂不支持开空单。
- pindex: 在使用set_subportfolios创建了多个仓位时，指定subportfolio 的序号, 从 0 开始, 比如 0为 指定第一个 subportfolio, 1 为指定第二个 subportfolio，默认为0。
- close_today: 平今字段，close_today: 平今字段，仅对上海国际能源中心，上海期货交易所，中金所生效，其他交易所将会报错（其他交易所没有区分平今与平昨，均按照先开先平的方法处理）。 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。

#### 返回值

Order对象或者None, 如果创建委托成功, 则Order对象, 失败则None

#### 示例

```python
#卖出价值为10000元的平安银行股票
order_value('000001.XSHE', -10000)
#买入价值为10000元的平安银行股票
order_value('000001.XSHE', 10000)
order_value('688001.XSHG', 100, MarketOrderStyle(10)) #科创板设置保护价, 买入时成交价不得高于10元
```


### order_target_value

调整标的仓位到value价值，注意使用此接口下单时若指定的标的有未完成的订单，则先前未完成的订单将会被取消

#### 参数

- security: 标的名字
- value: 期望的标的最终价值，value = 最新价 * 手数 * 保证金率（股票为1） * 乘数（股票为100）
- style: 参见OrderStyle, None代表MarketOrder
- side: 'long'/'short'，操作多单还是空单。默认为多单。
- pindex: 在使用set_subportfolios创建了多个仓位时，指定subportfolio 的序号, 从 0 开始, 比如 0为 指定第一个 subportfolio, 1 为指定第二个 subportfolio，默认为0。
- close_today: 平今字段，close_today: 平今字段，仅对上海国际能源中心，上海期货交易所，中金所生效，其他交易所将会报错（其他交易所没有区分平今与平昨，均按照先开先平的方法处理）。 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。
- 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。 close_today = False, 优先平昨仓，昨仓不足部分平今仓
- 不管close_today是True还是False，此函数只会产生一个订单，区别在于平仓时的手续费计算，平昨仓使用close_commission对应手续费率，平今仓使用close_today_commission手续费率。
- close_today = True, 只平今仓，今仓不足的时候，订单将会被废单。
- close_today = False, 优先平昨仓，昨仓不足部分平今仓

#### 返回值

Order对象或者None, 如果创建委托成功, 则Order对象, 失败则None

#### 示例

```python
#卖出平安银行所有股票
order_target_value('000001.XSHE', 0)
#调整平安银行股票仓位到10000元价值
order_target_value('000001.XSHE', 10000)
order_target_value('688001.XSHG', 100, MarketOrderStyle(10)) #科创板设置保护价, 买入时成交价不得高于10元
```


### cancel_order

取消订单

#### 参数

- order: [Order]对象或者order_id

#### 返回值

Order对象或者None, 如果取消委托成功, 则Order对象, 委托不存在None

#### 示例

```python
#每个交易日结束运行
def after_trading_end(context):
    # 得到当前未完成订单
    orders = get_open_orders()
    # 循环，撤销订单
    for _order in orders.values():
        cancel_order(_order)
```


### get_open_orders

获得当天的所有未完成的订单

#### 返回值

一个dict, key是order_id, value是[Order]对象

#### 示例

```python
#每个交易日结束运行
def after_trading_end(context):
    #得到当前未完成订单
    orders = get_open_orders()
    for _order in orders.values():
        log.info(_order.order_id)
```


### get_orders

获取当天的所有订单

#### 参数

- order_id: 订单 id
- security: 标的代码，可以用来查询指定标的的所有订单
- status: [OrderStatus]， 查询特定订单状态的所有订单

#### 返回值

一个dict, key是order_id, value是[Order]对象

#### 示例

```python
#每个交易日结束运行
def after_trading_end(context):
    #得到当天所有订单
    orders = get_orders()
    for _order in orders.values():
        log.info(_order.order_id)

    # 根据订单id查询订单
    get_orders(order_id='1517627499')   

    # 查询所有标的为 000002.XSHE 的订单
    get_orders(security='000002.XSHE')  

    # 查询订单状态为 OrderStatus.held 的所有订单
    get_orders(status=OrderStatus.held)

    # 查询标的为 000002.XSHE 且状态为 OrderStatus.held 的所有订单
    get_orders(security='000002.XSHE', status=OrderStatus.held)
```


### get_trades

获取当天的所有成交记录, 一个订单可能分多次成交

#### 返回值

一个dict, key是trade_id, value是[Trade]对象

#### 示例

```python
#每个交易日结束运行
def after_trading_end(context):
    #得到当天所有成交记录
    trades = get_trades()
    for _trade in trades.values():
        log.info(_trade.trade_id)
```


### inout_cash

账户转入或转出资金，当日的出入金从当日开始记入成本，用于计算收益，即当日结束计算收益时的本金是包含当日出入金金额的；

#### 参数

- cash： 可正可负，正为入金，负为出金。
- pindex： 在使用set_subportfolios创建了多个仓位时，指定subportfolio 的序号, 从 0 开始, 比如 0为 指定第一个 subportfolio, 1 为指定第二个 subportfolio，默认为0。

#### 示例

```python
# 查看账户可用资金
log.info('账户可用资金：',context.portfolio.subportfolios[0].available_cash)
# 增加资金：6666
inout_cash(6666, pindex=0)
# 查看增加资金之后账户的可用资金
log.info('账户可用资金：',context.portfolio.subportfolios[0].available_cash)
```


### batch_submit_orders

对一系列标的进行批量委托，委托时会对每一个委托进行验资验券，若其中任一个委托校验失败，则整个委托将会失败

#### 参数

- security: 标的代码
- amount: 交易数量, 正数表示买入, 负数表示卖出
- style: 参见[order styles], None代表MarketOrder
- side: 'long'/'short'，操作多单还是空单。默认为多单，股票、基金暂不支持开空单。
- pindex: 在使用set_subportfolios创建了多个仓位时，指定subportfolio 的序号, 从 0 开始, 比如 0 指定第一个 subportfolio, 1 指定第二个 subportfolio，默认为0。
- close_today: 平今字段。 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓 close_today = False, 优先平昨仓，昨仓不足部分平今仓 对其他交易所标的： close_today = True, 优先平今，超出则平昨仓 close_today = False, 优先平昨，超出则平今仓
- 对上海国际能源中心，上海期货交易所，中金所的标的： close_today = True, 只平今仓 close_today = False, 优先平昨仓，昨仓不足部分平今仓
- 对其他交易所标的： close_today = True, 优先平今，超出则平昨仓 close_today = False, 优先平昨，超出则平今仓
- close_today = True, 只平今仓
- close_today = False, 优先平昨仓，昨仓不足部分平今仓
- close_today = True, 优先平今，超出则平昨仓
- close_today = False, 优先平昨，超出则平今仓

#### 返回值

一个包含Order对象的list

#### 示例

```python
#买入平安银行和福耀玻璃各股票100股
orders=[{
        "security":"000001.XSHE",
        "amount":100,
        "pindex":0},
{
        "security":"600660.XSHG",
        "amount":100,
        "pindex":0},
]

batch_submit_orders(orders)
```


### batch_cancel_orders

批量撤单

#### 参数

- orders：列表，包含订单对象或订单ID。


### g

全局对象 g，用来存储用户的各类可被pickle.dumps函数序列化的全局数据


### Context

subportfolios: 当前单个操作仓位的资金、标的信息，是一个SubPortfolio 的数组

#### 示例

```python
def handle_data(context, data):

    #获得当前回测相关时间
    year = context.current_dt.year
    month = context.current_dt.month
    day = context.current_dt.day
    hour = context.current_dt.hour
    minute = context.current_dt.minute
    second = context.current_dt.second
    #得到"年-月-日"格式
    date = context.current_dt.strftime("%Y-%m-%d")
    #得到周几
    weekday = context.current_dt.isoweekday()

    # 获取总账户的持仓价值
    positions_value = context.portfolio.positions_value

    # 总权益的累计收益
    returns = context.portfolio.returns

    # 获取仓位subportfolios[0]的可用资金
    available_cash = context.subportfolios[0].available_cash

    # 获取subportfolios[0]中多头仓位的security的持仓成本
    hold_cost = context.subportfolios[0].long_positions[security].hold_cost

    # 这是一个dict,键是标的代码,值是对应的position对象
    long_positions_dict  = context.subportfolios[0].long_positions    
    for position in list(long_positions_dict.values()):  
        print("标的:{0},总仓位:{1},标的价值:{2}".format(position.security,position.total_amount,position.value))
```


### SubPortfolio


### Portfolio

账户当前的资金，标的信息，即所有标的操作仓位的信息汇总。如未使用 SubPortfolioConfig 设置多仓位，默认只有subportfolios[0]一个仓位，Portfolio 指向该仓位。注意区分多仓和空仓。


### Position

持有的某个标的的信息,注意区分多仓和空仓


### SecurityUnitData

一个单位时间内的股票的数据


### tick 对象

一个 tick 所包含的信息。 tick 中的信息是在 tick 事件发生时， 盘面的一个快照。


### Trade对象

订单的一次交易记录,一个订单可能分多次交易 关于order/trader对象及订单处理


### Order对象

买卖订单 关于order/trader对象及订单处理 以csv格式保存order、trade、position数据

#### 注意事项

- 不可以在策略中保存当天的订单信息到下一个或者之后的交易日使用；


### OrderStatus

#### 注意事项

订单状态数据类型为Enum，判断时可以转为字符串，示例代码如下：


### OrderStyle

具体订单处理方法请查看订单处理>>> 下单方式, 有如下子类


### Event


### record ♠

我们会帮您在图表上画出收益曲线和基准的收益曲线，您也可以调用record函数来描画额外的曲线。 因为我们是按天展现的，如果您使用按分钟回测，我们画出的点是您最后一次调用record的值（不是每分钟的）。 以16:00为界限，16:00之后绘制的属于第二天。

#### 返回值

None

#### 示例

```python
# 初始化函数，设定基准等等
def initialize(context):
    # 开启动态复权模式(真实价格)
    set_option('use_real_price', True)
    # 设置日志级别为info
    log.set_level('order', 'info')

def handle_data(context, data):
    d = data['000001.XSHE']
    # d是一个SecurityUnitData结构体，会画出每个单元时间(天或分钟)的平均价,开始价,结束价
    record(price=d.price, open=d.open, close=d.close)
    # 也可以画一条值为100的直线
    record(price=100)
```


### send_message ♠

给用户自己发送消息, 暂时只支持微信消息.

#### 返回值

True/False, 表示是否发送成功. 当发送失败时, 会在日志中显示错误信息.

#### 示例

```python
send_message("测试消息")
```

#### 注意事项

- 要使用模拟交易发送微信功能, 必须绑定及开启微信通知；
- 此功能只能在 聚宽官网的实时运行模拟交易 中使用, 回测中使用会直接忽略, 无任何提示；有关实时和延时运行
- 请注意区分自定义消息和下单通知，send_message对应的是自定义微信消息，下单通知是模拟交易策略有下单时（交易详情页面有下单记录）同时发送微信消息；
- 自定义消息只要绑定了微信，都会发送；下单信息只有开启具体模拟交易的微信通知开关，此策略才发送微信消息；
- 下单通知：每个账号每天最多60条；自定义消息每个账号每天最多 5 条, 超出会发送失败，需要更多条数可以使用积分兑换
- 自定义消息长度不得超过 200 个字符, 也不能包含回车和换行这些特殊字符，否则会发送失败
- 一个账号模拟交易只能被一个用户绑定，多个微信绑定后，前面失效，以最后一个绑定的微信号为准


### log

分级别打log,跟python的logging模块一致 print输出的结果等同于log.info, 但是print后面的每一个元素会占用一行

#### 参数

- order: 调用order系列API产生的log
- history: 调用history系列API(history/attribute_history/get_price)产生的log
- strategy: 您自己在策略代码中打的log
- system：系统日志，除以上三类之外的日志

#### 返回值

None

#### 示例

```python
log.info(history(10)) # 打印出 history(10)返回的结果
log.info("Selling %s, amount=%s", security, amount) # 打印出一个格式化后的字符串
print(history(10), data, context.portfolio)
```
```python
log.set_level(name, level)
```
```python
# 设置日志级别为debug
log.set_level('order', 'debug')

**注意**  
 - 尽量设置日志级别为debug，或者不设置（使用系统默认级别），有利于您快速的发现问题；
 - 模拟交易中，需要修改日志级别，可以在after_code_changed中，重新设置日志级别。
```


### write_file

将回测或者模拟交易的数据写入投资研究path文件, 写入后, 您可以立即在研究模块中看到这个文件,默认在投资研究的根目录 在回测及模拟交易中读取/写入研究中不同格式的文件

#### 参数

- path: 相对路径, 相对于您的私有空间的根目录的路径
- content: 文件内容, str或者unicode, 如果是unicode, 则会使用UTF-8编码再存储.可以是二进制内容.
- append: 是否是追加模式, 当为False会清除原有文件内容，默认为False.

#### 返回值

None 如果写入失败(一般是因为路径不合法), 会抛出异常

#### 示例

```python
write_file("test.txt", "hello world")

# 写入沪深300的股票到HS300.stocks.json文件中
import json
write_file('HS300.stocks.json', json.dumps(get_index_stocks('000300.XSHG')))

# 把 DataFrame 表保存到文件
df = attribute_history('000001.XSHE', 5, '1d') #获取DataFrame表
write_file('df.csv', df.to_csv(), append=False) #写到文件中

## 详细用法可以参考文档：https://www.joinquant.com/post/580 以及 https://www.joinquant.com/view/community/detail/a9f7577b37265f78ffc2c6bb2467d47e?type=1
```


### read_file

在回测及模拟交易中读取你的私有文件(您的私有文件可以在研究模块中看到) 在回测及模拟交易中读取/写入研究中不同格式的文件

#### 返回值

文件的原始内容, 不做任何decode.

#### 示例

```python
#解析json文件
import json
content = read_file('HS300.stocks.json')
securities = json.loads(content)
log.info(securities)

#解析csv文件（python2环境）
import pandas as pd
from six import StringIO
body=read_file("open.csv")
data=pd.read_csv(StringIO(body))

#解析csv文件（python3环境）
import pandas as pd
from six import BytesIO
body=read_file("open.csv")
data=pd.read_csv(BytesIO(body))

## 详细用法可以参考文档：https://www.joinquant.com/post/580
```

#### 注意事项

- 不能在官网的回测及模拟中读取您本地的文件，本地文件需要上传到官网的投资研究中；
- 支持读取csv, excel, json等格式文件，具体教程参考在回测及模拟交易中读取研究中不同格式的文件；
- 注意区分Python2和Python3，


### 自定义python库

您可以在把.py文件放在'研究'的根目录, 然后在回测中就可以通过import的方式来引用此文件. 比如

#### 注意事项

- 此方法主要用来读取研究根目录中的.py文件，读取其他格式的文件请参考read_file;
- 暂时只能import研究根目录下的.py文件, 还不能import子目录下的文件(比如通过 import a.b.c 来引用a/b/c.py)


### create_backtest

通过一个策略ID从研究中创建回测，只能在研究中使用，目前不支持在回测及模拟交易中使用；

#### 参数

- algorithm_id: 策略ID，从策略编辑页的 url 中获取, 比如 '/algorithm/index/edit?algorithmId=xxxx'，则策略ID为: xxxx。如下图所示：
- start_date: 回测开始日期
- end_date: 回测结束日期
- frequency: 数据频率，支持 day, minute, tick
- initial_cash: 初始资金
- extras: 额外参数，一个 dict， 用于设置全局的 g 变量，如 extras={'x':1, 'y':2}，则回测中 g.x = 1, g.y = 2，需要注意的是，该参数的值是在 initialize 函数执行之后才设置给 g 变量的，所以这会覆盖掉 initialize 函数中 g 变量同名属性的值
- name: 回测名, 用于指定回测名称, 如果没有指定则默认采用策略名作为回测名
- initial_positions: 初始持仓。持仓会根据价格换成现金加到初始资金中，如果没有给定价格则默认获取股票最近的价格。格式如下:
- code：策略代码。现在支持从研究中传入策略代码进行回测。指定之后将使用传入的代码来创建回测。
- benchmark: 为回测设置基准。默认为None，表示使用策略中原有set_benchmark设置的基准。若不为None，则表示使用当前传入的基准覆盖原策略的基准。benchmark支持的基准同set_benchmark
- python_version: 创建回测的python的版本，2或者3，默认为2(python2);注意客户端没有这个参数，默认python3的
- use_credit:是否允许消耗积分新建回测。当每个自然日内编译运行、回测超过免费时间时，继续运行每30分钟需消耗2积分。默认为False，表示不允许消耗积分新建回测，设为True表示接受消耗积分新建回测。需注意，对于已经在运行中的回测，此配置不生效。

#### 返回值

一个字符串, 即 backtest_id

#### 示例

```python
algorithm_id = "xxxx"
extra_vars = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
initial_positions = [
    {
        'security':'000001.XSHE',
        'amount':'100',
    },
    {
        'security':'000063.XSHE',
        'amount':'100',
        'avg_cost': '1.0'
    },
]

params = {
    "algorithm_id": algorithm_id,
    "start_date": "2015-10-01",
    "end_date": "2016-07-31",
    "frequency": "day",
    "initial_cash": "1000000",
    "initial_positions": initial_positions,
    "extras": extra_vars,
}

created_bt_id = create_backtest(**params)
print(created_bt_id)
```
```python
code = """
# 导入函数库
from jqdata import *

# 初始化函数，设定基准等等
def initialize(context):
    # 设定沪深300作为基准
    set_benchmark('000300.XSHG')
    # 开启动态复权模式(真实价格)
    set_option('use_real_price', True)
    # 输出内容到日志 log.info()
    log.info('初始函数开始运行且全局只运行一次')
    # 过滤掉order系列API产生的比info级别低的log
    # log.set_level('order', 'info')

    ### 股票相关设定 ###
    # 股票类每笔交易时的手续费是：买入时佣金万分之三，卖出时佣金万分之三加千分之一印花税, 每笔交易佣金最低扣5块钱
    set_order_cost(OrderCost(close_tax=0.001, open_commission=0.0003, close_commission=0.0003, min_commission=5), type='stock')

    ## 运行函数（reference_security为运行时间的参考标的；传入的标的只做种类区分，因此传入'000300.XSHG'或'510300.XSHG'是一样的）
      # 开盘前运行
    run_daily(before_market_open, time='09:00', reference_security='000300.XSHG') 
      # 开盘时运行
    run_daily(market_open, time='09:30', reference_security='000300.XSHG')
      # 收盘后运行
    run_daily(after_market_close, time='15:30', reference_security='000300.XSHG')

## 开盘前运行函数     
def before_market_open(context):
    # 输出运行时间
    log.info('函数运行时间(before_market_open)：'+str(context.current_dt.time()))

    # 给微信发送消息（添加模拟交易，并绑定微信生效）
    send_message('美好的一天~')

    # 要操作的股票：平安银行（g.为全局变量）
    g.security = '000001.XSHE'

## 开盘时运行函数
def market_open(context):
    log.info('函数运行时间(market_open):'+str(context.current_dt.time()))
    security = g.security
    # 获取股票的收盘价
    close_data = attribute_history(security, 5, '1d', ['close'])
    # 取得过去五天的平均价格
    MA5 = close_data['close'].mean()
    # 取得上一时间点价格
    current_price = close_data['close'][-1]
    # 取得当前的现金
    cash = context.portfolio.available_cash

    # 如果上一时间点价格高出五天平均价1%, 则全仓买入
    if current_price > 1.01*MA5:
        # 记录这次买入
        log.info("价格高于均价 1%%, 买入 %s" % (security))
        # 用所有 cash 买入股票
        order_value(security, cash)
    # 如果上一时间点价格低于五天平均价, 则空仓卖出
    elif current_price < MA5 and context.portfolio.positions[security].closeable_amount > 0:
        # 记录这次卖出
        log.info("价格低于均价, 卖出 %s" % (security))
        # 卖出所有股票,使这只股票的最终持有量为0
        order_target(security, 0)

## 收盘后运行函数  
def after_market_close(context):
    log.info(str('函数运行时间(after_market_close):'+str(context.current_dt.time())))
    #得到当天所有成交记录
    trades = get_trades()
    for _trade in trades.values():
        log.info('成交记录：'+str(_trade))
    log.info('一天结束')
    log.info('##############################################################')

"""


algorithm_id = "xxxx"
extra_vars = {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5}
initial_positions = [
    {
        'security':'000001.XSHE',
        'amount':'100',
    },
    {
        'security':'000063.XSHE',
        'amount':'100',
        'avg_cost': '1.0'
    },
]

params = {
    "algorithm_id": algorithm_id,
    "start_date": "2015-10-01",
    "end_date": "2016-07-31",
    "frequency": "day",
    "initial_cash": "1000000",
    "initial_positions": initial_positions,
    "extras": extra_vars,
}

created_bt_id = create_backtest(code=code, **params)
```


### get_backtest

研究中获取回测与模拟交易信息，只能在研究中使用，目前不支持在回测及模拟交易中使用；使用方法及参考教程：

#### 参数

- backtest_id: 回测ID，从回测详情页以及模拟交易详情页的 url 中获取, 比如 '/algorithm/backtest/detail?backtestId='以及'/algorithm/live/index?backtestId='，则回测ID为:xxxx。如下图所示：

#### 示例

```python
gt = get_backtest("xxxx")

gt.get_status()        # 获取回测状态
gt.get_params()        # 获取回测参数
gt.get_results()       # 获取收益曲线
gt.get_positions()     # 获取所有持仓列表
gt.get_orders()        # 获取交易列表
gt.get_records()       # 获取所有record()记录
gt.get_risk()          # 获取总的风险指标
gt.get_period_risks()  # 获取分月计算的风险指标
gt.get_balances()      # 获取回测每日市值
```


### normalize_code

将其他形式的股票代码转换为聚宽可用的股票代码形式。

#### 示例

```python
#输入
codes =  ('000001', 'SZ000001', '000001SZ', '000001.sz', '000001.XSHE')
print(normalize_code(codes ))

#输出
['000001.XSHE', '000001.XSHE', '000001.XSHE', '000001.XSHE', '000001.XSHE']
```


### enable_profile ♠


### set_subportfolios

#### 参数

- cash: 仓位初始资金
- type: 可操作标的的类型，'stock' / 'index_futures' / 'futures' / 'stock_margin' / 其中 stock 包括股票和基金，index_futures 指金融期货，futures 包含股指期货和商品期货，stock_margin 为融资融券账户 示例


### SubPortfolio

某个仓位的资金，标的信息，如不使用 SubPortfolioConfig 设置多仓位，默认只有subportfolios[0]一个仓位，Portfolio 指向该仓位。每个策略最多可以创建100个 subportfolio。


### transfer_cash

从序号为 from_pindex 的 subportfolio 转移 cash 到序号为 to_pindex 的 subportfolio 资金转移及时到账

#### 示例

```python
# 从subportfolio[0] 向 subportfolio[1] 转移 500000
transfer_cash(from_pindex=0, to_pindex=1, cash=500000)
```


### handle_tick

该函数在策略订阅的标的产生 tick 事件时被调用一次。如果没有 tick 事件， 则不会被调用。

#### 参数

- context: context 对象, 存放有当前的账户/标的持仓信息
- tick: tick 对象， 存放了触发 handle_tick 事件的 tick 数据。

#### 示例

```python
def handle_tick(context, tick):
    log.info(tick)
```


### subscribe

订阅标的的 tick 事件， 必须在频率为 tick 的回测、模拟中使用。

#### 参数

- security：要订阅的标的代码或代码列表。目前支持订阅股票、期货、中证指数、场内基金，不能直接订阅主力合约、期货指数合约代码。 每个策略，回测中不限订阅标的数量，模拟交易时中最多可同时订阅100个标的。
- frequency：目前必须使用'tick'


### unsubscribe

取消订阅标的的 tick 事件

#### 参数

- security：要取消订阅的标的代码或代码列表。
- frequency：目前必须使用'tick'


### unsubscribe_all

取消订阅所有 tick 事件

