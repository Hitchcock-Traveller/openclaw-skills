---
name: agent-reach
description: |
  Agent-Reach - 给 AI Agent 一键装上全网感知能力。支持 Twitter/X、Reddit、YouTube、B站、小红书、GitHub、微信公众号等平台的搜索和读取。
  需要先安装：pip install https://github.com/Panniantong/agent-reach/archive/main.zip && agent-reach install --env=auto
  安装完成后用 agent-reach doctor 检查状态。
  触发：安装 agent-reach、配置推特、配置小红书、配置代理、查看热搜、搜索推特、搜 Reddit。
allowed-tools: [Command(bash)]
tags: [internet, social-media, search, twitter, youtube, reddit, github, bilibili, xiaohongshu, news]
---

# Agent Reach

给 AI Agent 一键装上全网感知能力的安装器和诊断工具。

**核心定位**：安装器 + 诊断工具 + 配置工具。安装后 Agent 直接调用上游工具（bird, yt-dlp, mcporter, gh 等），无需经过 Agent Reach 包装层。

## 安装命令

### 全自动安装（推荐）

```bash
pip install https://github.com/Panniantong/agent-reach/archive/main.zip
agent-reach install --env=auto
```

### 安全模式（不自动装系统包）

```bash
pip install https://github.com/Panniantong/agent-reach/archive/main.zip
agent-reach install --env=auto --safe
```

### 预览模式（只显示会做什么，不实际安装）

```bash
agent-reach install --env=auto --dry-run
```

## 核心 CLI 命令

| 命令 | 功能 |
|------|------|
| `agent-reach install --env=auto` | 全自动安装（安装依赖 + 配置） |
| `agent-reach doctor` | 显示各渠道状态（健康检查） |
| `agent-reach watch` | 快速健康检查 + 更新检查 |
| `agent-reach check-update` | 检查新版本 |
| `agent-reach configure twitter-cookies "..."` | 配置 Twitter Cookie |
| `agent-reach configure proxy URL` | 配置代理（解锁 Reddit + B站） |
| `agent-reach configure groq-key gsk_xxx` | 配置 Groq API（播客转录） |
| `agent-reach uninstall` | 卸载 |

## 上游工具直接调用

安装后直接调用上游工具，不需要经过 agent-reach：

### Twitter/X

```bash
# 搜索推文
bird search "关键词" -n 10

# 读取单条推文
bird read https://x.com/user/status/123

# 发推（需配置 Cookie）
bird post "内容"
```

### YouTube

```bash
# 获取视频元数据
yt-dlp --dump-json "https://youtube.com/watch?v=xxx"

# 提取字幕
yt-dlp --write-sub --skip-download "URL"
```

### B站（哔哩哔哩）

```bash
# 获取视频元数据
yt-dlp --dump-json "https://bilibili.com/video/BVxxx"

# 提取字幕
yt-dlp --write-sub --skip-download "URL"
```

### GitHub

```bash
# 查看仓库
gh repo view owner/repo

# 搜索仓库
gh search repos "关键词"

# 查看 Issue
gh issue view 123 --repo owner/repo
```

### 全网搜索（Exa - 免费无需 Key）

```bash
# 通过 mcporter 调用
mcporter call 'exa.web_search_exa(query="关键词", numResults=10)'
```

### 网页读取（Jina Reader - 免费）

```bash
curl -s "https://r.jina.ai/https://目标URL"
```

### RSS 订阅

```bash
python3 -c "import feedparser; d=feedparser.parse('RSS_URL'); print(d.entries)"
```

### 微信公众号

```bash
# 搜索公众号文章（通过搜狗）
curl -s "https://weixin.sogou.com/weixin?type=1&query=关键词"
```

### 微博

```bash
# 热搜
curl -s "https://weibo.com/ajax/statuses/hot_band"
```

### Reddit（需要代理，服务器部署时）

```bash
curl -s "https://reddit.com/r/xxx.json?limit=10"
```

## 平台配置

### Twitter 配置

1. 安装 Chrome 插件 Cookie-Editor
2. 登录 x.com
3. Cookie-Editor → Export → Header String
4. 配置：

```bash
agent-reach configure twitter-cookies "完整的 cookie 字符串"
```

### 代理配置（服务器部署需要）

```bash
agent-reach configure proxy http://user:pass@ip:port
```

推荐使用 Webshare ($1/月)。

### 小红书配置

1. 安装 Docker
2. 运行 MCP 服务：

```bash
docker run -d --name xiaohongshu-mcp -p 18060:18060 xpzouying/xiaohongshu-mcp
mcporter config add xiaohongshu http://localhost:18060/mcp
```

3. 配置 Cookie：

```bash
agent-reach configure xhs-cookies "cookie 字符串"
```

### 小宇宙播客转录

```bash
agent-reach configure groq-key gsk_你的key
# 使用
bash ~/.agent-reach/tools/xiaoyuzhou/transcribe.sh "播客链接"
```

## 健康检查

安装完成后运行：

```bash
agent-reach doctor
```

这会显示每个渠道的状态：
- ✅ = 正常
- ❌ = 不可用
- ⚠️ = 需要配置

## OpenClaw 定时监控（可选）

创建每日自动检查任务：

```
运行 agent-reach watch 命令。
如果输出包含"全部正常"，不需要通知用户，静默结束。
如果输出包含问题（❌ ⚠️）或新版本（🆕），把完整报告发给用户。
```

## 支持的平台一览

| 平台 | 装好即用 | 需要配置 |
|------|---------|---------|
| 网页读取 | ✅ | — |
| YouTube | ✅ | — |
| RSS | ✅ | — |
| GitHub | ✅ | — |
| Twitter/X | 读单条推文 | 搜索+发推（需 Cookie） |
| B站 | 本地字幕提取 | 服务器需代理 |
| Reddit | 搜索（通过 Exa） | 读帖子（需代理） |
| 小红书 | — | Docker + Cookie |
| 微信公众号 | ✅ | — |
| 微博 | ✅ | — |
| V2EX | ✅ | — |
| 全网搜索 | — | Exa MCP（自动配置） |

## 安全说明

- Cookie 只存在本地 `~/.agent-reach/config.yaml`
- 不自动装系统包（安全模式）
- 完全开源可审查
