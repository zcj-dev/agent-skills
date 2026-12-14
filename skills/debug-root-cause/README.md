# debug-root-cause

## 它做什么
报错排查按"读完整堆栈 → 复现 → 隔离环境变量 → 最小修复 → 回归验证"死流程走，禁止瞎猜乱改。用于终端报错、脚本失败、接口 4xx/5xx、依赖冲突。

## 何时触发
见 SKILL.md 的 whenToUse 字段。

## 用法
把本目录放进你的 agent 的 skills 目录（如 Claude Code 的 .claude/skills/），agent 会在匹配任务时自动加载。
