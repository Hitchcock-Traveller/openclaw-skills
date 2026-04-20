---
name: skill_health_tracker
description: |
  skill_health_tracker - 观察 OpenClaw Agent 执行失败模式并跟踪 Tool 效果。
  
  功能：
  - 扫描 session 日志分析失败模式
  - 跟踪 Tool 执行成功率（read, write, exec, web_search 等）
  - 记录错误类型和频率
  - 生成健康报告
  
  触发方式：
  - 用户发送 "检查 skill 健康" 或 "/skill-health"
  - Skill 自动分析最近 session 日志
  - 返回健康报告和改善建议
  
allowed-tools: [Command(bash), Read(file)]
tags: [openclaw, monitoring, health, skill-observability]
---

# skill_health_tracker Skill

观察 OpenClaw Agent 执行失败模式并跟踪 Tool 效果。

## 工作流程

```
用户发送 "检查 skill 健康" → skill_health_tracker → 分析 Session 日志 → 生成健康报告
```

## 数据来源

### Session 日志位置
```
~/.openclaw/agents/<agent_id>/sessions/*.jsonl
```

### 日志格式 (JSONL)
```json
{"type":"message","role":"assistant","stopReason":"error","errorMessage":"Request timed out."}
{"type":"message","role":"toolResult","toolName":"exec","isError":false,...}
```

### 关键字段
| 字段 | 说明 |
|------|------|
| `type: "message"` | 消息记录 |
| `role: "assistant"` | Assistant 请求（统计总请求） |
| `role: "toolResult"` | Tool 执行结果（统计 Tool 成功率） |
| `stopReason` | 停止原因 (stop, error, toolUse) |
| `errorMessage` | 错误信息（当 stopReason=error 时） |
| `toolName` | 工具名称（exec, read, write, web_search 等） |
| `isError` | Tool 执行是否出错 |

## 错误分类

| 错误类型 | 关键词 | 示例 |
|----------|--------|------|
| API 超时 | timed out, timeout | "Request timed out" |
| Rate Limit | rate limit | "rate limit exceeded" |
| 认证错误 | auth, unauthorized | "Invalid Authentication" |
| 文件未找到 | enoent, no such file | "File Not Found" |
| 其他 API 错误 | - | 其他错误 |

## 健康指标

1. **错误率**: 错误数 / 总请求数
2. **Tool 成功率**: 各 Tool 成功/失败统计
3. **常见错误 Top 5**: 按频率排序
4. **健康状态**: 🟢<5%, 🟡5-15%, 🔴>15%

## 输出格式

```markdown
# Skill 健康报告

## 总体状态
- 总请求数: N
- 错误数: N  
- 错误率: XX%
- 健康状态: 🟢良好 / 🟡注意 / 🔴异常

## Tool 执行统计
| Tool | 成功 | 错误 | 成功率 |
|------|------|------|--------|
| web_fetch | 21 | 0 | 100% |
| read | 19 | 0 | 100% |
| write | 11 | 0 | 100% |

## Top 5 错误
1. "Request timed out" - 5次 (50%)

## 建议
1. 关注 API 超时问题
```

## 触发命令

| 命令 | 说明 |
|------|------|
| `检查 skill 健康` | 检查所有 agent 健康状态 |
| `/skill-health` | 同上 |
| `/skill-health --since 24` | 检查最近 24 小时 |
| `/skill-health <agent_id>` | 检查指定 agent |

## 命令行使用

```bash
# 默认检查所有 agent 最近 72 小时
python skill_health.py

# 指定 agent 和时间范围
python skill_health.py --agent main --since 24
```

## 文件结构

```
~/.openclaw/skills/skill_health_tracker/
├── SKILL.md           # 本文件
└── skill_health.py    # 分析脚本
```

## 注意事项

1. **只读操作**: 仅分析日志，不修改任何文件
2. **隐私保护**: 报告中不包含具体对话内容
3. **定期检查**: 建议每日运行一次健康检查
