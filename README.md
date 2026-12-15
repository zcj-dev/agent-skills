# agent-skills

[![GitHub release](https://img.shields.io/github/v/release/zcj-dev/agent-skills)](https://github.com/zcj-dev/agent-skills/releases)
[![CI](https://github.com/zcj-dev/agent-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/zcj-dev/agent-skills/actions/workflows/ci.yml)
[![Secret Scan](https://github.com/zcj-dev/agent-skills/actions/workflows/secret-scan.yml/badge.svg)](https://github.com/zcj-dev/agent-skills/actions/workflows/secret-scan.yml)
![license](https://img.shields.io/badge/license-MIT-green)
![deps](https://img.shields.io/badge/deps-zero-lightgrey)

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

## 校验

每个 skill 的 frontmatter 都会被 CI 校验（目录名 = `name`、`description` 单行非空、body 非空且 < 8 KB）：

```bash
python scripts/validate_skills.py        # 逐个校验 skills/
python -m unittest discover -s tests -p "test_*.py" -v
```

本地新增一个 skill 后先跑一遍，再提 PR —— 校验脚本本身就是这个仓库的验收标准。

## 许可

MIT
