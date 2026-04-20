---
name: maxdo-opencode
description: |
  maxdo-opencode - 通过飞书远程控制 OpenCode 执行开发任务的 Skill。
  
  功能：
  - 接收飞书消息中的开发指令
  - 调用 OpenCode Server API 创建会话并执行任务
  - 异步执行避免 HTTP 超时
  - 定期轮询获取执行结果
  - 通过飞书返回执行结果
  
  前提条件：
  - OpenCode Server 必须运行在 http://127.0.0.1:4096
  - 飞书机器人已配置完成
  
  使用方式：
  用户发送开发指令给飞书机器人，Skill 自动：
  1. 创建 OpenCode 会话
  2. 异步发送开发指令
  3. 轮询获取结果
  4. 通过飞书返回结果
allowed-tools: [Command(bash)]
tags: [opencode, remote-development, feishu, async]
---

# maxdo-opencode Skill

通过飞书远程控制 OpenCode 执行开发任务的 Skill。

## 工作流程

```
飞书消息 → OpenClaw → maxdo-opencode Skill → OpenCode Server (异步)
                                                      ↓
飞书返回结果 ← Skill 解析结果 ← 定期轮询 ← OpenCode 执行
```

## 前提条件

1. **OpenCode Server 运行中**
   ```bash
   opencode serve --port 4096 --hostname 127.0.0.1
   ```

2. **验证服务器健康**
   ```bash
   curl http://127.0.0.1:4096/global/health
   # 应返回: {"healthy": true, "version": "1.x.x"}
   ```

## 使用方式

### 命令行调用
```bash
python ~/.openclaw/skills/maxdo-opencode/maxdo_opencode.py "<开发指令>" [会话标题]
```

### 示例
```bash
# 创建文件
python ~/.openclaw/skills/maxdo-opencode/maxdo_opencode.py "Create a file hello.txt with content Hello World"

# 修改代码
python ~/.openclaw/skills/maxdo-opencode/maxdo_opencode.py "Fix the bug in src/utils.ts"

# 搜索代码
python ~/.openclaw/skills/maxdo-opencode/maxdo_opencode.py "Find all usages of useState in src/"
```

## API 端点

| 端点 | 方法 | 描述 |
|------|------|------|
| `/global/health` | GET | 健康检查 |
| `/session` | POST | 创建会话 |
| `/session/:id/prompt_async` | POST | 异步发送消息 |
| `/session/:id/message` | GET | 获取消息/结果 |

## 返回结果格式

```json
{
  "success": true,
  "message": "[OK] 执行完成\n\n执行结果:\n...",
  "session_id": "ses_xxx",
  "raw_result": {...}
}
```

## 文件结构

```
~/.openclaw/skills/maxdo-opencode/
├── SKILL.md           # 本文件
└── maxdo_opencode.py  # Python 脚本
```

## 注意事项

1. **异步执行**: prompt_async 立即返回204，实际执行在后台进行
2. **轮询机制**: 脚本每5秒轮询一次，最多60次
3. **超时设置**: 默认超时约5分钟
4. **工作目录**: OpenCode 在用户主目录 `C:\Users\rog` 下工作
