# quantKiro

用于生成类 Kiro 的金融量化 spec prompt 的仓库。

- kiro 与 kiro-cn：仅供参考使用
- kiro-quant：实际使用的规范与模板（入口：kiro-quant/spec.md）
- 仓库性质：Prompt 规范仓库，不提供也不维护任何 Python/JS 等执行环境

## 目录说明

- kiro/：英文参考规范
- kiro-cn/：中文参考规范
- kiro-quant/：实际使用规范与模板
  - 入口文档：kiro-quant/spec.md（包含工作流、示例与接口摘要）
- joinQuant/：示例策略文件，仅作风格与接口参考，非运行环境

## 快速开始

1) 阅读 kiro-quant/spec.md，理解规范目标、范围与产物
2) 按“三阶段工作流”推进文档与实现计划
   - 阶段一：需求（EARS，用例驱动）
   - 阶段二：设计（架构/接口/数据/错误/测试）
   - 阶段三：任务清单（可执行的实现计划）
3) 建议的文件布局（feature_name = quant-kiro）
   - .kiro/specs/quant-kiro/requirements.md
   - .kiro/specs/quant-kiro/design.md
   - .kiro/specs/quant-kiro/tasks.md

将上述文档作为外部代理或协作工具的 Prompt 输入即可，不要尝试在本仓库内运行代码。

## 适用范围与边界

- 平台聚焦：JoinQuant 回测/研究/模拟环境
- 示例聚焦：择时与多因子典型用例，范式参考 multiple_factors_strategy.py，并深度集成 JoinQuant API
- 明确不包含：任何 Python/JS 执行环境、依赖安装或运行脚本
- Issue/PR 范围：限 Prompt/Spec 的结构、表达、术语与示例改进，不处理执行环境相关问题

## 贡献指南

- 提交前对齐“需求→设计→任务”的工作流，引用编号保持可追溯
- 变更 KIro 风格与术语时，保持中英文目录一致性（kiro 与 kiro-cn）
- 勿提交任何敏感或个人信息
- 以小步迭代为主，专注可操作的增量改进

## 参考入口

- 实际使用规范：kiro-quant/spec.md
- 参考规范：kiro/spec.md、kiro-cn/spec.md