---
name: tencent-news
description: 腾讯新闻CLI - 终端里的智能资讯管家，支持查询早晚报、热点新闻、AI精选内容
version: "1.0.0"
author: OpenClaw Community
homepage: https://github.com/openclaw/skills
tags:
  - news
  - tencent
  - cli
  - china
metadata:
  openclaw:
    requires:
      bins:
        - tencent-news-cli
      env:
        - TENCENT_NEWS_API_KEY
    primaryEnv: TENCENT_NEWS_API_KEY
---

# 腾讯新闻 CLI (tencent-news)

终端里的智能资讯管家，让你在命令行中获取全天候资讯。

## 功能

| 命令 | 作用 |
|------|------|
| `tencent-news-cli morning` | 查询今日早报 |
| `tencent-news-cli evening` | 查询今日晚报 |
| `tencent-news-cli hot` | 查询热点新闻榜 |
| `tencent-news-cli ai-daily` | 查询AI精选内容（默认） |
| `tencent-news-cli help` | 查看所有支持的命令 |

## 安装要求

### 1. 安装 CLI

**Mac / Linux:**
```bash
curl -fsSL https://mat1.gtimg.com/qqcdn/qqnews/cli/hub/tencent-news/setup.sh | sh
```

**Windows:**
```powershell
irm https://mat1.gtimg.com/qqcdn/qqnews/cli/hub/tencent-news/setup.ps1 | iex
```

**NPM (跨平台):**
```bash
npm i @tencentnews/cli@latest -g
```

### 2. 配置 API Key

1. 获取 API Key: https://news.qq.com/exchange?scene=appkey
2. 在终端配置:
```bash
tencent-news-cli apikey-set YOUR_API_KEY
```
3. 验证配置:
```bash
tencent-news-cli apikey-get
```

## 使用示例

### 基础查询

```
你: 帮我看看今天的早报
AI: (执行) tencent-news-cli morning

你: 最新AI动态有哪些？
AI: (执行) tencent-news-cli ai-daily

你: 现在的热点新闻
AI: (执行) tencent-news-cli hot
```

### 进阶用法

#### 定时推送早报

在OpenClaw中设置定时任务，每天早上8点自动拉取早报：

```bash
# 配合Cron Job
0 8 * * * tencent-news-cli morning >> ~/morning-news.txt
```

#### AI摘要增强

让大模型对新闻进行摘要：

```
你: 用一句话总结今天的AI精选新闻
AI: 
1. 执行 tencent-news-cli ai-daily 获取内容
2. 使用LLM提炼关键信息
3. 输出简洁摘要
```

## 环境变量

| 变量名 | 必需 | 说明 |
|--------|------|------|
| `TENCENT_NEWS_API_KEY` | 是 | API密钥 |
| `TENCENT_NEWS_INSTALL` | 否 | 自定义安装目录 |
| `TENCENT_NEWS_CLI_BASE_URL` | 否 | CLI下载源URL |

## 故障排查

**问题: 命令未找到**
```bash
# 检查是否安装成功
which tencent-news-cli

# 重新安装
curl -fsSL https://mat1.gtimg.com/qqcdn/qqnews/cli/hub/tencent-news/setup.sh | sh
```

**问题: API Key无效**
```bash
# 重新设置API Key
tencent-news-cli apikey-set YOUR_NEW_API_KEY
```

**问题: 权限错误 (Linux/Mac)**
```bash
chmod +x ~/.tencent-news-cli/bin/tencent-news-cli
```

## 参考链接

- 官方介绍: https://news.qq.com/rain/a/20260407AINewsCLI
- API Key申请: https://news.qq.com/exchange?scene=appkey
