---
name: subagent-orchestration
description: |
  Sub-agent 并行任务调度指南。让 AI Agent 学会主动拆分任务、并行执行、汇总结果。
  触发：用户要求并行执行多个任务、同时做多件事、快速完成复杂任务。
allowed-tools: [Command(bash)]
tags: [subagent, parallel, orchestration, multi-task]
---

# Sub-agent 并行任务调度

当用户要求同时做多件事、或任务可拆分时，主动使用 sub-agent 并行执行。

## 何时使用

适合并行的场景：
- **并行研究**：分析多个竞品、搜索多个平台
- **长任务后台化**：写长文、生成图片、跑脚本
- **多版本生成**：同时生成不同风格/平台的内容
- **流水线拆分**：研究 → 写稿 → 校对

不适合并行的场景：
- B 任务依赖 A 的结果（需顺序执行）
- 任务之间需要共享中间状态

## 使用工具

### 启动 sub-agent

```
sessions_spawn(
  task="具体任务描述",
  label="任务标签",
  runtime="subagent",
  model="可选指定模型"
)
```

### 查看状态

```
subagents(action="list")
```

### 终止任务

```
subagents(action="kill", target="任务ID或all")
```

### 引导任务

```
subagents(action="steer", target="任务ID", message="新的指示")
```

## 配置参数

在 `~/.openclaw/openclaw.json` 中可配置：

```json
{
  "agents": {
    "defaults": {
      "subagents": {
        "maxConcurrent": 8,
        "maxSpawnDepth": 2,
        "runTimeoutSeconds": 900
      }
    }
  }
}
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| maxConcurrent | 最大并发数 | 8 |
| maxSpawnDepth | 嵌套深度（2=主→调度→执行） | 1 |
| runTimeoutSeconds | 超时自动停止 | 900秒 |

## 最佳实践

### 1. 明确任务描述

每个 sub-agent 的任务要**独立、完整、明确**：

```
# 好例子
sessions_spawn(task="调研 Jasper AI：价格、功能、适合人群，输出 JSON", label="jasper")

# 差例子（太模糊）
sessions_spawn(task="研究 AI 写作工具", label="ai-writing")
```

### 2. 嵌套调度（两层）

当任务复杂时，用两层结构：

```
主 Agent
  └── 调度 Agent（分析任务、拆分、派发）
        ├── 执行 Agent 1（竞品分析）
        ├── 执行 Agent 2（价格对比）
        └── 执行 Agent 3（用户评价）
```

启用嵌套：`maxSpawnDepth: 2`

### 3. 任务标签

用 `label` 标记任务，便于追踪：

```
sessions_spawn(task="...", label="竞品-jasper")
sessions_spawn(task="...", label="竞品-copyai")
sessions_spawn(task="...", label="竞品-writesonic")
```

### 4. 超时设置

复杂任务设置超时：

```
sessions_spawn(
  task="写一篇 3000 字的技术博客",
  label="博客",
  runTimeoutSeconds=600
)
```

## 示例命令

### 并行研究

```
帮我同时调研三个 AI 写作工具：Jasper、Copy.ai、Writesonic
```

Agent 会自动：
1. 派三个 sub-agent 并行搜索
2. 各自整理信息
3. 汇总成对比报告

### 长任务后台化

```
用 subagent 帮我写这篇博客，内容在 /tmp/draft.md
```

### 多版本生成

```
同时生成三个版本：
1. 公众号版（3000字，深度的）
2. 微博版（140字，有话题感）
3. 小红书版（800字，emoji，年轻人风格）
```

### 带模型指定的并行

```
用 Haiku 并行执行这 5 个搜索，用 Opus 最终汇总
```

## 注意事项

1. **Token 消耗**：每个 sub-agent 消耗独立 token
2. **无持久记忆**：sub-agent 不能读主 Agent 的 Memory 文件
3. **结果汇报**：完成后结果会推送给主 Agent
