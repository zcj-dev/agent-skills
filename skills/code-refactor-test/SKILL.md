---
name: code-refactor-test
description: 改代码前先读上下文与依赖，改完必须跑测试/语法检查拿到真实输出，零报错才准交付。用于重构、修 bug、加功能、改配置。
whenToUse: 任何要动 .py / .ps1 / .yaml / .json / .md 代码或配置的任务
---

# 代码重构与测试流（Code Refactor & Test SOP）

## 铁律

1. **没读过的文件不许改**——先读全文，不要凭文件名猜内容。
2. **不盲改、不直接覆盖**——先定位依赖与调用点，再做最小改动。
3. **没有验证输出 = 没做完**——交付前必须贴出可复现的检查结果。
4. **一次只解决一件事**——顺手"优化"无关代码等于制造新 Bug。

## 步骤 1｜改前：读上下文 + 定位依赖

1. 确认工作区根目录（`working_directory`），确认目标文件在哪个子项目（不同子项目规则可能不同，先看各自的 README/AGENTS）。
2. `glob` 找文件 → `grep` 找引用点（谁调用它、它调用谁、配置键名从哪来）→ `read` 读全文。
3. 依赖清单必须写清：调用方 / 被调用方 / 配置来源（`config.yaml`、`.env`、机器级 patch 文件、skill 目录）。
4. 先用两句话说清"改什么、为什么改、可能影响谁"，再动手。

## 步骤 2｜改中：最小改动

- 优先 `edit`（精确替换）而不是整文件重写；整文件重写只用于新建文件。
- 保持原有命名/风格/换行；不引入新依赖而不同步写进"依赖清单"。
- 涉及密钥的改动：只写 `.env.example` 占位符，**绝不把真实 Key 写进任何会被提交或贴进对话的文件**。
- 改配置类文件（YAML/JSON/patch）：改完立刻做语法解析检查。

## 步骤 3｜改后：必须验证（按类型选）

| 目标类型 | 验证命令 |
|---|---|
| Python | `python -m py_compile <file>`；有测试则 `python -m pytest -q`，无 pytest 用 `python -m unittest discover` |
| PowerShell | `pwsh -NoProfile -Command "$e=$null; [System.Management.Automation.Language.Parser]::ParseFile('<file>',[ref]$null,[ref]$e); if($e){$e}"` |
| YAML | `python -c "import yaml,sys;yaml.safe_load(open('<file>',encoding='utf-8'))"` |
| JSON | `python -c "import json;json.load(open('<file>',encoding='utf-8'))"` |
| 脚本行为 | 小样本实跑（限制条数/时间/并发），贴真实 stdout/stderr |

- 跑不通就按 `debug-root-cause` 流程定位，不允许"看起来对"。
- 有 Git 时给 `git diff --stat` + 关键片段；无 Git 时给出改动前后对照。

## 步骤 4｜收尾

- 同步上下文到 `AGENTS.md`（见 `context-memory-sync`）。
- 汇报格式：**改了什么 → 为什么 → 验证命令与真实输出 → 还剩什么风险**。

## 禁止行为

- ❌ 没读就写：`edit` 的 `old_string` 必须来自真实读到的内容。
- ❌ 静默吞错：捕获异常后必须留日志/落盘样本。
- ❌ 改完不验：没有命令输出就不算交付。
- ❌ 顺手重构无关代码。
