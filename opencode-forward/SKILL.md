---
name: opencode-forward
description: |
  将开发任务转发到 OpenCode 执行。通过 ACP Agent 启动 OpenCode 会话并执行任务。
  
  触发场景：
  - 用户要求执行代码开发任务
  - 用户要求创建、修改、搜索代码文件
  - 用户要求在 OpenCode 中执行开发任务
  
  使用 sessions_spawn 配合 runtime="acp" 来转发任务。
allowed-tools: [sessions_spawn, sessions_detail, sessions_message]
tags: [opencode, acp, forward, coding, development]
---

# OpenCode Forward Skill

将开发任务转发到 OpenCode 通过 ACP Agent 执行。

## 工作原理

```
用户消息 → OpenClaw Main Agent → opencode-forward Skill → sessions_spawn(runtime="acp", agentId="opencode")
                                                              ↓
                                              ACP Agent (acpx) → OpenCode Server
                                                              ↓
                                              执行结果返回 → Main Agent → 用户
```

## 使用方式

当用户请求开发任务时，使用 `sessions_spawn` 转发：

```
sessions_spawn(
  task="<用户开发指令>",
  runtime="acp",
  agentId="opencode",
  thread=true,
  mode="session"
)
```

## 参数说明

| 参数 | 必填 | 说明 |
|------|------|------|
| task | 是 | 要转发给 OpenCode 的开发任务描述 |
| runtime | 是 | 固定值 `"acp"` |
| agentId | 是 | 固定值 `"opencode"` |
| thread | 是 | 设为 `true` 创建线程会话 |
| mode | 是 | 设为 `"session"` 保持会话 |

## 示例任务

### 创建文件
```
sessions_spawn(
  task="Create a file hello.txt with content 'Hello from OpenCode'",
  runtime="acp",
  agentId="opencode",
  thread=true,
  mode="session"
)
```

### 搜索代码
```
sessions_spawn(
  task="Find all files containing 'useState' in the src directory",
  runtime="acp",
  agentId="opencode",
  thread=true,
  mode="session"
)
```

### 执行开发任务
```
sessions_spawn(
  task="Fix the login bug in src/auth.ts where the token validation fails",
  runtime="acp",
  agentId="opencode",
  thread=true,
  mode="session"
)
```

## 注意事项

1. **工作目录**: OpenCode 在 `C:\Users\rog` 下工作
2. **异步执行**: sessions_spawn 会立即返回 session_id
3. **获取结果**: 使用 sessions_detail 查看执行结果
4. **持续对话**: thread=true 保持会话可用于后续跟进
