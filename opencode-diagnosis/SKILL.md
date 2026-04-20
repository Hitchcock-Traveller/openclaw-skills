# OpenCode + OpenClaw 诊断 Skill

## 描述
诊断 OpenClaw Gateway、OpenCode Server、Feishu WebSocket 连接状态，自动识别并尝试修复常见问题。

## 触发条件
当用户报告以下问题时自动触发：
- "OpenClaw 不响应"
- "飞书机器人不回复"
- "Gateway 停止"
- "OpenCode 连接问题"
- "诊断" 或 "troubleshoot"

## 诊断项目

### 1. OpenClaw Gateway 状态
```bash
openclaw status
```
- 检查 Runtime 状态
- 检查 Feishu Channel 状态
- 检查 Sessions 数量

### 2. OpenClaw Gateway HTTP 响应
```bash
curl -s --connect-timeout 5 http://127.0.0.1:18789/
```
- 返回 HTML 说明 Gateway HTTP 正常
- Connection refused 说明 Gateway 未运行

### 3. OpenCode Server 状态
```bash
curl -s http://127.0.0.1:4096/global/health
```
- 返回 `{"healthy":true}` 说明正常
- Connection refused 说明 OpenCode Server 未运行

### 4. Feishu WebSocket 连接
从 `openclaw status` 的 Channels 部分查看：
- `Feishu: ON, State: OK` = 正常
- `Feishu: ON, State: Error` = 需要检查

## 常见问题修复

### 问题1: Gateway 显示 NSSM Service stopped
**不一定是真的问题** - Gateway 可能正在运行。
验证方法：
```bash
curl -s http://127.0.0.1:18789/
```
如果返回 HTML，说明 Gateway 实际在运行。

修复命令：
```bash
openclaw gateway restart
```

### 问题2: Feishu 不回复消息
检查项：
1. Feishu 配置中 dmPolicy 是否为 pairing
2. 用户是否已配对（在飞书中发送 /pair 命令）

### 问题3: OpenCode Server 未运行
启动命令：
```bash
# 方法1: 直接启动
opencode

# 方法2: 使用辅助脚本
~/.openclaw/skills/maxdo-opencode/start-opencode-server.bat
```

### 问题4: maxdo-opencode Skill 不工作
检查 Python 脚本是否返回正确格式：
```bash
python ~/.openclaw/skills/maxdo-opencode/maxdo_opencode.py "test message"
```

## 输出格式

诊断完成后输出：
```
## 诊断报告

| 组件 | 状态 | 说明 |
|------|------|------|
| OpenClaw Gateway | ✅/❌ | 说明 |
| OpenCode Server | ✅/❌ | 说明 |
| Feishu WebSocket | ✅/❌ | 说明 |

## 已修复的问题
- 问题1及修复

## 仍需手动处理
- 问题列表
```

## 关键端口参考
- OpenClaw Gateway: **18789**
- OpenCode Server: **4096**

## 相关文件
- OpenClaw 配置: `~/.openclaw/openclaw.json`
- OpenCode 配置: `~/.opencode/oh-my-opencode.json`
- Skills 目录: `~/.openclaw/skills/`
