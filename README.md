# agent-skills

三份给 AI coding agent 用的通用工程 SOP（SKILL.md）：

| skill | 解决什么 |
|---|---|
| [`scraping-headless-ops`](./skills/scraping-headless-ops/SKILL.md) | 写抓取/无头脚本时默认带上 UA 轮换、延迟抖动、指数退避、断点续传、失败样本落盘 |
| [`debug-root-cause`](./skills/debug-root-cause/SKILL.md) | 报错排查死流程：读完整堆栈 → 复现 → 隔离环境 → 最小修复 → 回归验证 |
| [`code-refactor-test`](./skills/code-refactor-test/SKILL.md) | 改代码前先读上下文，改完必须跑验证拿到真实输出 |

## 用法

把任意一个 `skills/<name>/` 目录复制进你的 agent 的 skills 目录：

- Claude Code：`.claude/skills/<name>/SKILL.md`
- 任何支持 Agent Skills 标准的工具：让 agent 读取该目录即可

## 为什么值得用

- **省时间**：每条 SOP 都是踩过坑的流程（429 重试边界、safe_path 坑、改完必须验）
- **可预期**：固定的输出结构，agent 汇报有章法
- **小而快**：每个 skill 只有 2–4 KB，不占 context

## 许可

MIT