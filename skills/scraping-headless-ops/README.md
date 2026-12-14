# scraping-headless-ops

> 给 AI coding agent 的爬虫/无头自动化硬化 SOP：让新建的抓取脚本默认自带防封与可恢复能力。

## 它做什么

写抓取/无头脚本时默认内置：**UA 轮换 · 延迟抖动 · 指数退避重试 · 断点续传 · 限速与并发上限 · 失败样本落盘 · Cookie 隔离**。用于爬虫、批量采集、Playwright/无头浏览器任务、对外 API 轮询。

## 何时触发

- 要写新的抓取/采集/无头浏览器脚本
- 已有爬虫被限流（429）、被识别、中途挂了要从头再来
- 批量接口轮询、需要断点续传的长任务

## 示例：输入 → 输出

**你只需要说**（输入）：

```
帮我抓 https://example.com/products 的 500 个商品，存成 CSV，中途断了要能续。
```

**agent 加载本 skill 后会按 SOP 产出**（输出）：

```
scripts/fetch_products.py            # 主脚本
  ├─ 3 个真实 UA 轮换（同会话固定）
  ├─ 请求间隔 1.2s ±30% 随机抖动
  ├─ 重试：超时/5xx/429 走 base*2^n + jitter，最多 4 次；403/404 不重试
  ├─ 状态写 state/products.state.jsonl，每条完成即 flush
  ├─ 并发：总 4 / 单域名 2；尊重 Retry-After
  └─ 失败项写 errors/products.2026-12-15.jsonl
state/products.state.jsonl
errors/products.2026-12-15.jsonl
report/products.summary.json          # {"total":500,"ok":487,"failed":13,"retries":21,"elapsed_s":642}

自检测试：
$ python -m py_compile scripts/fetch_products.py    # exit 0
$ python scripts/fetch_products.py --limit 3
  {"total":3,"ok":3,"failed":0,"retries":0,"elapsed_s":4.1}
```

**针对失败/限流场景**，agent 会给出的处理方式（输出）：

```
现象：第 120 条开始返回 429，Retry-After: 30
处理：等待 30s 后继续（拒绝 5xx 盲重试），并记录到 retries
      累计重试 21 次 → 报告里给出「失败 Top 原因：429 限流(87%)」
```

## 什么时候不该用它

- 单条一次性请求（`curl` 能解决的事不值得套壳）
- 需要绕过登录/付费墙/隐私数据的采集 —— skill 明令禁止

## 许可

MIT
