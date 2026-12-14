# scraping-headless-ops

## 它做什么
写抓取/无头脚本时默认内置 UA 轮换、延迟抖动、指数退避重试、断点续传、限速与失败样本落盘。用于爬虫、批量采集、Playwright/无头浏览器任务。

## 何时触发
见 SKILL.md 的 whenToUse 字段。

## 用法
把本目录放进你的 agent 的 skills 目录（如 Claude Code 的 .claude/skills/），agent 会在匹配任务时自动加载。
