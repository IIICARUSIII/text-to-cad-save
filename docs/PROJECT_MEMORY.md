# PROJECT_MEMORY

## 2026-07-02 19:40:10

- 稳定决策：自动图纸生成子项目后续放在独立路径 `G:\codex\自动图纸生成` 下，不放在 `text-to-cad` 仓库内；`G:\codex\text-to-cad` 只作为上游 CAD skill / Runner 能力依赖。
- 稳定决策：第一版自动图纸生成项目定义为“单人使用的小团队架构版 MVP”。
- 稳定决策：第一版使用 Node.js 本地 Web 服务、SQLite、本地文件存储和本机 Codex CLI Runner；架构上预留局域网访问、共享口令、远程 Runner、MCP Runner 和未来 PostgreSQL 迁移。
- 稳定决策：第一版主链路为自然语言输入、混合解析、结构化草稿、提交前补齐关键参数、确认草稿、创建 job、生成 STEP 和 GLB、自动检查、人工确认、revision job。
- 稳定决策：第一版普通模式优先支持安装板/转接板和 L 型支架/简单支架；后续零件类型通过 `partTypes/<name>/` 模块扩展。

## 2026-07-02 23:48:38

- 稳定决策：本仓库远端分层应为 `upstream=https://github.com/earthtojake/text-to-cad.git`、`origin=https://github.com/IIICARUSIII/text-to-cad-save.git`；本地 `develop` 保持用于同步上游，用户改动放在 `codex/*` 功能分支并推送到 fork。
