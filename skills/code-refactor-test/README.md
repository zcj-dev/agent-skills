# code-refactor-test

## 它做什么
改代码前先读上下文与依赖，改完必须跑测试/语法检查拿到真实输出，零报错才准交付。用于重构、修 bug、加功能、改配置。

## 何时触发
见 SKILL.md 的 whenToUse 字段。

## 用法
把本目录放进你的 agent 的 skills 目录（如 Claude Code 的 .claude/skills/），agent 会在匹配任务时自动加载。
