# debug-root-cause

> 给 AI coding agent 的报错排查死流程：**读完整堆栈 → 复现 → 隔离环境 → 最小修复 → 回归验证**，禁止瞎猜乱改。

## 它做什么

任何报错、异常、超时、接口 4xx/5xx、依赖冲突出现时，强制 agent 走固定流程，一次只改一个变量，不靠"加个 try/except"蒙混过关。

## 何时触发

- 终端命令报错、脚本失败、测试变红
- 接口返回 4xx/5xx、请求超时、数据异常
- 依赖冲突、环境变量/端口/解释器配错

## 示例：输入 → 输出

**你只需要说**（输入）：

```
跑 python server.py 报 ModuleNotFoundError: No module named 'market'，帮我修。
```

**agent 加载本 skill 后会按 SOP 产出**（输出）：

```
现象：python server.py --port 8765 → ModuleNotFoundError: No module named 'market'
复现：cd <项目目录> && python -c "import market"
      → 稳定复现（跑 2 次一致）
根因：当前目录不在 sys.path 里（Python 以 safe_path 模式启动），
      「当前目录」目录下的 market.py 不在搜索路径
隔离检查：
  - sys.executable → 用错解释器？（确认了是项目预期那个）
  - python -c "import sys; print(sys.flags.safe_path)" → True
修复：移除/禁用触发 safe_path 的 *.pth 文件（保留 .bak 备份）
验证：
  $ python -c "import market; print('market ok')"   → exit 0
  $ python -m py_compile server.py                    → exit 0
  $ # 单条最小场景重跑 → 原报错消失
回滚点：<原文件>.bak-20261215
```

## 什么时候不该用它

- 纯"怎么用"的问题（不是故障，查文档即可）
- 需要大范围重写才能解决的架构问题（先走 `code-refactor-test`）

## 许可

MIT
