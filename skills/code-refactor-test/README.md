# code-refactor-test

> 给 AI coding agent 的改码纪律：**改前先读上下文与依赖，改完必须跑验证拿到真实输出**，零报错才准交付。

## 它做什么

约束任何要动 `.py` / `.ps1` / `.yaml` / `.json` / `.md` 的任务按固定步骤走：先读全文 → 定位调用方/被调用方/配置来源 → 最小改动 → 按文件类型跑语法检查/测试 → 汇报真实输出。

## 何时触发

- 重构、修 bug、加功能
- 改配置文件（YAML/JSON）、改脚本、改文档
- 任何要 `edit` 现有文件的任务

## 示例：输入 → 输出

**你只需要说**（输入）：

```
把 config.yaml 里的 timeout 从 30 改成 60。
```

**agent 加载本 skill 后会按 SOP 产出**（输出）：

```
步骤 1｜改前：
  - glob 找到 config.yaml（1 处）
  - grep "timeout" 找引用点：3 个脚本读它（a.py:12, b.py:44, c.py:7）
  - read config.yaml 全文，确认 timeout 只用于 HTTP 请求，不用于 DB
  - 一句话：改 timeout 30→60，影响 3 个调用方，均为独立 HTTP 请求，无副作用
步骤 2｜改中：
  - edit 精确替换 1 行（不改动其它键、不改格式）
步骤 3｜改后验证（YAML 类型）：
  $ python -c "import yaml; yaml.safe_load(open('config.yaml', encoding='utf-8'))"
    → exit 0（语法解析通过）
  $ git diff --stat   → config.yaml | 2 +-
汇报：
  改了什么：config.yaml timeout 30 → 60
  为什么：需要更长的请求超时
  验证：yaml.safe_load → exit 0；git diff 仅 1 行变动
  残留风险：依赖该 timeout 的 3 个调用方若存在重试，总耗时上限同步延长
```

## 什么时候不该用它

- 一次性的临时脚本或 throwaway 命令 —— 不用套这层流程
- 纯聊天问答（不涉及改文件）

## 许可

MIT
