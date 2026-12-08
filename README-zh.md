# 开发流程草图

给**新项目**用的、与技术栈无关的起点。这里有 Agent 生命周期、角色、Gate 和空产物壳。没有产品、没有已批准 PRD、没有应用代码。

英文权威入口：[README.md](README.md)。流程权威：[docs/process/DEVELOPMENT_WORKFLOW.md](docs/process/DEVELOPMENT_WORKFLOW.md)，中文：[docs/process/DEVELOPMENT_WORKFLOW-zh.md](docs/process/DEVELOPMENT_WORKFLOW-zh.md)。

## 这里有什么

| 有 | 没有 |
|---|---|
| 生命周期、Gate、五种批准 | 另一产品的角色、屏幕、令牌、API |
| Agent 角色、skill、rules | 已批准的 PRD 或编码授权 |
| 产品 / 技术 / UI 空壳 | TypeScript、pnpm、Electron 或 `apps/` |
| UI/UX 工程标准（试点） | 可直接套用的视觉主题 |

克隆后的状态是 **产品发现尚未开始**。没有任何产物是 `APPROVED`。

## 新项目怎么开始

1. 把本仓库拷贝或克隆到空目录。不要拷另一产品的 `docs/product`、`docs/technical/<旧 slug>` 或 `docs/ui-ux/<旧 slug>`。
2. 用你的 Agent 工具打开这个目录。Agent 必须先读 `AGENTS.md` 和 `docs/process/DEVELOPMENT_WORKFLOW.md`。
3. 说：**开始「产品名」的产品发现**。若 `docs/product/PROJECT-PROFILE.md` 里还没有产品名或目录 slug，这就是第一个问题。
4. 按下面的阶段走。你的每一次批准只解锁下一阶段。批准 PRD 不等于可以写代码。

以后如果技术设计认定有多个可独立部署的面、并且要共享库，再按 [docs/process/REPOSITORY-LAYOUT.md](docs/process/REPOSITORY-LAYOUT.md) 选用 pnpm 的 `apps/` + `packages/` 单体仓库。克隆时不要先建这套布局。

令牌和追溯校验脚本**不要**在克隆时拷进来。等本产品有界面且有规范令牌文件后再写，见 [scripts/ui-ux/README.md](scripts/ui-ux/README.md)。不要复制另一产品 `*.mjs` 里的路径。

## 新项目流程

```text
填写 PROJECT-PROFILE
  → 1. 产品发现（访谈、决策日志、PRD 草稿）
  → 需求基线 Gate（Requirements Reviewer）
  → PRD 草稿 Gate（PRD Quality Auditor）
  → 2. 你批准 PRD
  → 2A. UI 方向与 Gate 1 页面集（无界面则跳过）
  → 3. 技术设计（先看真实仓库，不假定技术栈）
  → 架构基线 Gate
  → 详细设计评审 Gate
  → 4. 你批准技术设计
  → 5. 实现计划
  → 6. 你确认计划
  → 7. UI/UX 设计（档案写明没有界面则可跳过）
  → UI/UX 设计评审 Gate
  → 8. 你批准 UI/UX 及计划增量
  → 9. 另一次编码授权
  → 10. 编码与测试
  → 11. 评审与交付
  → 另一次部署授权
```

评审人 PASS 不是你的批准。磁盘上有文件不是 `APPROVED`。确认计划不是编码授权。

小改动（修 bug、不增加行为的微调）不走完整生命周期：见主流程第 1A 节。

`.claude/settings.json` 会拦截源码写入，直到你执行 `mkdir -p .process && touch .process/coding-authorized`；删除该文件即重新上锁。

UI/UX 视觉审查（阶段 5/8）使用 `http://127.0.0.1:8765/hifi/index.html`。这个地址不是生成器。阶段 4 之后，按屏幕 ID × 页面规格状态在 `docs/ui-ux/<slug>/previews/hifi/` 写标本，最后写目录页，再用 HTTP 提供 `previews/`。细则：`docs/process/UI_UX_DESIGN.md` 第 10 节。Gate 2 组件在同一源的 `gate2-component-gallery.html`。

## 怎么改本草图

流程改进应写进**这里**，不要只留在某个产品仓库。按 `docs/process/DEVELOPMENT_WORKFLOW.md` 第 8 节：先改本权威工作流，再改阶段文件（设计质量门改 `UI_UX_DESIGN.md`）、中文译本、`ENGINEERING-STANDARD.md`、`PROJECT-ADOPTION-CHECKLIST.md`，以及 `.claude/`、`.cursor/`、`.codex/`、`.agents/` 下的角色与 skill 镜像。不要把更好的审查面（例如 HTTP hub）只写在某个产品仓库里。

对 Agent 可用的原话示例：

| 时机 | 你说 |
|---|---|
| 刚克隆 | 开始「产品名」的产品发现。先填 PROJECT-PROFILE，不要写代码。 |
| PRD 草稿看起来对 | 我批准这份 PRD。开始技术设计。 |
| 技术设计完整 | 我批准完整技术设计。开始写实现计划。 |
| 计划可接受 | 我确认这份实现计划。开始 UI/UX 设计。 |
| 设计可接受 | 我批准 UI/UX 和计划增量。 |
| 可以写代码 | 我授权实现「范围」；不要部署。 |
| 可以上线 | 我授权部署到「环境」。 |

## 产物路径

以 `docs/product/PROJECT-PROFILE.md` 为准：

| 产物包 | 路径 |
|---|---|
| 档案、决策日志、PRD | `docs/product/` |
| 技术设计 | `docs/technical/<product-slug>/` |
| UI/UX | `docs/ui-ux/<product-slug>/` |

## 流程文件

- [产品发现](docs/process/PRODUCT_DISCOVERY.md)
- [技术设计](docs/process/TECHNICAL_DESIGN.md)
- [UI/UX 设计](docs/process/UI_UX_DESIGN.md)
- [编码与测试](docs/process/CODING_AND_TESTING-zh.md) · [English](docs/process/CODING_AND_TESTING.md)
- [UI/UX 工程标准](docs/ui-ux/ENGINEERING-STANDARD.md) · [中文](docs/ui-ux/ENGINEERING-STANDARD-zh.md)
- [项目采用清单](docs/ui-ux/PROJECT-ADOPTION-CHECKLIST.md)
- [可选仓库布局](docs/process/REPOSITORY-LAYOUT.md)
- [UI/UX 校验脚本（以后再加）](scripts/ui-ux/README.md)
- [生命周期速记](docs/process/LIFECYCLE-SKETCH-zh.md)

## 范围与授权

**本产品**已批准的 PRD 才是范围权威。本草图不再带任何其他产品的排除项。UI/UX 批准不授权写应用代码。编码和部署各自需要一次明确的「可以」。
