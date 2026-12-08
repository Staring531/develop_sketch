# 生命周期速记（索引，不是权威）

- 状态：非权威速记。本仓库就是给新项目用的流程提取。
- 权威：`docs/process/DEVELOPMENT_WORKFLOW.md`。各阶段细则仍在 `PRODUCT_DISCOVERY.md`、`TECHNICAL_DESIGN.md`、`UI_UX_DESIGN.md`、`CODING_AND_TESTING.md`。
- 英文为权威文本：`LIFECYCLE-SKETCH.md`。
- 不要用这份速记跳过 gate。评审人 PASS 不是用户批准。

## 1. 本草图已经包含什么

流程已经在本仓库里。填写本产品产物，不要拷贝另一产品的屏幕或令牌。

| 保留 | 新项目为什么需要 | 不要从另一产品拷贝 |
|---|---|---|
| 生命周期顺序和十一个编号步骤 | 每个产品同一套阶段顺序 | 角色、屏幕、API、品牌 |
| Gate 清单：评审人 gate vs 用户批准 gate | 评审完成 ≠ 用户已批准 | 旧的 PASS 报告 |
| 五种批准 | 避免只批了 PRD 就开始写代码 | 把合并当成批准 |
| 状态词 | `DRAFT` / `READY FOR USER REVIEW` / `APPROVED` / `BLOCKED` / `NOT AUTHORIZED` / `NOT RUN` | 文件存在就当成 APPROVED |
| 各阶段产物包 | 新切片用自己的目录，不覆盖别人 | 另一产品的令牌或关卡 1 页面 |
| Scope vs Taste | Taste 可用新页面集替换；Scope 不行 | 把 Taste 写成 PRD 禁令 |
| 独立评审规则 | 只出发现；不访谈、不改文件、不写代码 | 只靠 prompt 说“只读”当沙箱 |
| 视觉证据规则 | 截图 + 对比度；缺证据 = `NOT RUN` | 令牌检查当成视觉 PASS |
| HTTP 高保真 hub + 视觉停下 **V** | 用户打开 `http://127.0.0.1:8765/hifi/index.html`；**A** 是继续流水线 | `file://`、「HTML 已存在」、以 A 结尾的流程回顾 |
| 授权边界 | 文档 ≠ 代码 ≠ 提交 ≠ 部署 | 计划确认当成编码授权 |
| 追溯链 | AC → 流程 → 屏幕 → 组件 → API/IPC → 测试 | 没有 AC 的屏幕 |
| 主验证层 | 类型检查变绿不是 AC `PASS`；缺层是 `NOT RUN` | 把源码扫描当成 AC 映射 |

## 2. 端到端速记

```mermaid
flowchart TD
  D1["产品发现"] --> G1["需求基线 Gate<br/>Requirements Reviewer"]
  G1 --> G2["PRD 草稿 Gate<br/>PRD Quality Auditor"]
  G2 --> A1["用户批准 PRD"]
  A1 --> U2["UI/UX 第 0–2 阶段：Gate 1 页面集"]
  U2 --> T0["技术设计"]
  T0 --> G3["架构基线 Gate<br/>Technical Design Reviewer"]
  G3 --> G4["详细设计评审 Gate<br/>Technical Design Reviewer"]
  G4 --> A2["用户批准技术设计"]
  A2 --> P1["实现计划"]
  P1 --> A3["用户确认计划"]
  A3 --> U0["UI/UX 第 3–7 阶段"]
  U0 --> G5["UI/UX 设计评审 Gate"]
  G5 --> A4["用户批准 UI/UX 与计划增量"]
  A4 --> A5{"编码授权？"}
  A5 -->|否| Stop1["不写应用代码"]
  A5 -->|是| C1["编码与测试"]
  C1 --> A6{"部署授权？"}
  A6 -->|否| Stop2["不部署"]
  A6 -->|是| D2["部署或发布"]
```

## 3. 要保留的 Gate

两类都要提取。

**评审人 Gate**（只读，只出发现）：

| Gate | 何时 | 角色 | 报告 |
|---|---|---|---|
| 需求基线 | 角色、流程、规则、MVP 边界已成草稿 | Requirements Reviewer | `docs/product/reviews/requirements-review.md` |
| PRD 草稿 | 有 PRD 与 AC 初稿，且基线发现已处理或跟踪 | PRD Quality Auditor | `docs/product/reviews/prd-quality-report.md` |
| 架构基线 | 仓库分析 + 边界 + 领域 + 持久化 + 追溯 | Technical Design Reviewer | `docs/technical/.../reviews/architecture-review.md` |
| 详细设计评审 | 详细设计完成，架构发现已跟踪 | Technical Design Reviewer | `docs/technical/.../reviews/technical-design-review.md` |
| UI/UX 设计评审 | 第 1–6 阶段成包，且有截图 | UI/UX Design Reviewer | `docs/ui-ux/.../08-design-review.md` |

**用户批准 Gate**（只有用户）：

| 批准 | 解锁 | 不解锁 |
|---|---|---|
| PRD | UI 方向（第 0–2 阶段），然后技术设计 | 代码、部署 |
| 技术设计 | 实现计划 | 代码、部署 |
| 实现计划 | UI/UX 设计 | 代码、部署 |
| UI/UX 及计划增量 | 交接 | 代码、部署 |
| 编码授权 | 改应用源码（仅当存在 `apps/` 布局时才是 `apps/`） | 部署 |
| Git 提交 / PR / 合并 | 版本库 | 部署 |
| 部署 / 生产主机 | 发到指定主机 | 未点名的邮件提供方 |

## 4. 当空壳拷贝的产物包

文件名保持不变。每个产品或切片用自己的目录。

**产品**

- `docs/product/03-decision-log.md`
- PRD
- `docs/product/reviews/`

**技术设计**（`docs/technical/<产品>/` 或 `.../<切片>/`）

- `00` 仓库分析到 `09` 测试策略
- `10-implementation-plan.md`
- `technical-decisions/log.md`
- `reviews/`

**UI/UX**（`docs/ui-ux/<产品>/` 或 `.../<切片>/`）

- `00`–`13`，见 `UI_UX_DESIGN.md` §7
- `tokens/design-tokens.json`
- `previews/`：关卡 1 可打开页面集、关卡 2 组件标本
- `previews/hifi/index.html` 目录 + 标本（阶段 5）；用 HTTP 提供（`UI_UX_DESIGN.md` 第 10 节）
- `previews/screenshots/`：文件名带视口

**工程检查**（共享，标准未改就不要分叉）

- `docs/ui-ux/ENGINEERING-STANDARD.md`
- `docs/ui-ux/PROJECT-ADOPTION-CHECKLIST.md`
- 令牌 / 网站令牌 / 追溯脚本（有界面后再加；见 `scripts/ui-ux/README.md`）

## 5. UI/UX 内层速记（prompt 改页面发生在这里）

| 阶段 | 用户停下看什么 | 视觉权威 |
|---|---|---|
| 0 就绪分析 | 报告 | 还没有 |
| 1 信息架构 / 流程 / 屏幕 | 结构 | 还没有 |
| 2 简报 + 方向 | 确认简报，再打开方向 HTTP URL 后回 **V** | 那套 HTML/页面 |
| 3 令牌 + 组件 | 令牌基线、状态矩阵、标本 | 从关卡 1 抽出的令牌 + 必要状态扩展 |
| 4 线框 / 页面规格 | 先结构后抛光 | 区域，不是像素 |
| 5 高保真 + 交互 | 打开 `http://127.0.0.1:8765/hifi/index.html` 后回 **V** | 令牌和组件落到每个屏幕 ID × 状态 |
| 6 视觉校验 | **从 hub URL** 截图 + 对比度 + 简报符合度 | 关卡 1 对照高保真 |
| 7 独立评审 | 处理发现 | 评审人看图 |
| 8 就绪 | hub 上再一次 **V**；计划增量与编码授权分开 | 交接 |
| 9 交接 | 另一次编码授权 | 规格，不是应用源码 |

Taste 迭代应发生在**关卡 1 可打开页面集**（以及之后的高保真标本）上，而不是用 prompt 改生产环境的应用路由。

## 6. 前端设计能不能用网页做？

可以，用来改 **Taste 和标本页**。不能用来替代生命周期。

在浏览器里做设计：静态 HTTP 根目录是 `docs/ui-ux/<product-slug>/previews/`（`python3 -m http.server 8765`）。阶段 5 审查 URL 是 `http://127.0.0.1:8765/hifi/index.html`。不要用 `file://`。Hub 生成：`03-screen-inventory.md` 的屏幕 ID × `12-page-specifications.md` 的状态 → 静态 HTML 标本 → 目录 `hifi/index.html`。编码阶段再把令牌映射进应用样式。用 prompt 修线上页面，正是这份速记要停掉的昂贵循环。

设计网页只要满足这些，就和现有流程兼容：

1. 编码授权前只改**标本和 `tokens/design-tokens.json`**，不改应用路由。
2. 必须具备关卡 1 页面集（主工作屏、入口/表单、状态密集屏、导航壳）。
3. 写出校验脚本已经在检查的那份令牌 JSON。
4. 把窄屏和宽屏截图存进 `previews/screenshots/`。
5. Scope（字段、API、谁能看见什么）仍归 PRD / 技术设计。
6. 不跳过独立评审和用户批准。

如果网页是直接拖生产环境的 React 直到“看起来对”，那是编码，不是 UI/UX 设计。它会绕开关卡 1 权威和令牌基线。

建议分工：

| 表面 | 负责 |
|---|---|
| 设计预览应用（可选，新建） | 简报、方向、令牌、组件标本、高保真状态、导出截图 |
| 应用源码 | 编码授权后的实现、测试、运行时 |
| 对话 / 决策日志 | 产品问题、Scope、批准 |

预览应用要另一次产品/设计授权才能建。这份速记不授权建设它。

## 7. 编码验证速记

权威：`docs/process/CODING_AND_TESTING.md`。

| 保留 | 为什么 | 不要 |
|---|---|---|
| `09` 里每条 AC 一层主验证 | 没有该层的功能代码是 `NOT RUN` | 把类型检查或源码扫描当成 AC 映射 |
| 装置覆盖这条 AC 依赖的边界 | 更便宜的另一层不能替代 | 私自另写一套测试计划替代 `09` |
| 交付 `RUN` / `NOT RUN` / `FAIL` | AC 状态诚实 | 主层仍是 `NOT RUN` 却称功能完成 |
