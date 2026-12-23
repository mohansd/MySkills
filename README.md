# MySkills

个人 AI Skills 仓库。项目落地类 skills 位于 `product/`；每个 skill 目录以 `SKILL.md` 为入口，模板等补充材料放在各自的 `references/` 下。

## 项目落地 Skills

这组 skills 只规范项目落地关键阶段的**流程、决策、交付物与阶段门**，不指导具体实施细节（如技术选型、架构、接口与数据模型、页面实现、编码、测试或部署操作）。

| 顺序 | Skill | 用于 | 核心产出 |
|---|---|---|---|
| 1 | [requirements-analysis](product/requirements-analysis/SKILL.md) | 项目启动、需求澄清、需求自检或复核、需求变更 | 经自我确认的**需求基线**：目标与成功度量、范围、需求清单、优先级、验收意图 |
| 2 | [functional-design](product/functional-design/SKILL.md) | 基于已确认需求做功能设计、规格评审、功能变更 | **功能设计基线**：功能清单、流程、业务规则、异常与状态边界、验收要点 `AC-xxx` |
| 3 | [phased-delivery-acceptance](product/phased-delivery-acceptance/SKILL.md) | 交付规划、阶段/里程碑验收、最终验收、验收后变更 | **分阶段交付与验收计划**、阶段与最终**验收记录** |

### 阶段流转

```text
requirements-analysis
        │  需求基线 R-xxx（含验收意图）
        ▼
functional-design
        │  功能设计基线 F-xxx / AC-xxx
        ▼
phased-delivery-acceptance
        │  交付阶段 S1…Sn、逐项验收、最终验收
        ▼
验收通过并放行（或按变更流程回到相应基线）
```

### 共同约定

- **按顺序使用**：后一阶段只接收已确认的基线；输入缺失或未确认时，先回到对应阶段补齐，不用后续文档替代。
- **追踪 ID**：需求 `R-xxx`、功能 `F-xxx`、验收要点 `AC-xxx`、阶段 `S1…Sn`。每个必选项最终应能追溯到验收结果与证据。
- **标准先于验收**：验收要点属于功能设计基线；交付阶段可以明确证据和判定方式，但不能单方面改写。任何范围或标准变化都需影响分析、决定和版本更新。
- **确认与证据**：单人开发时，需求基线和功能设计基线由我自行确认；验收由我依据可追溯证据给出结论。无需额外确认角色或审批链，AI 不代替我做确认。
- **可裁剪，不跳门**：小项目可合并文档、会议或阶段，但不能省略范围、验收要点、自我确认和验收证据。
- **交付件只保留最终版本**：正式交付件只呈现当前有效的结果，不混入草稿、旧版本或被替换内容；变更记录作为附录文件单独保存。
- **只规范流程**：发现需要技术方案或实施细节时，记录为后续阶段输入，不在本组 skills 中展开。

### 使用方式

在对话中直接点名 skill，例如：

- “用 `requirements-analysis` 分析这个项目，输出需求基线。”
- “基于这份需求基线，用 `functional-design` 输出功能设计基线和验收要点。”
- “用 `phased-delivery-acceptance` 制定分阶段交付与验收计划，并做阶段验收。”

## 其他 Skills

| Skill | 用途 |
|---|---|
| [learn-new-tech](learn-new-tech/SKILL.md) | 从一手资料学习一项技术，并产出结构化学习文档 |
