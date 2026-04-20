---
name: local-graph
description: 本地知识库语义检索与图谱生成工具。当用户需要搜索知识库、语义检索、查询相关笔记、或者生成知识图谱时使用。底层调用 local-graph-run.py，支持通过自然语言查询相关笔记（RAG检索）、生成交互式知识图谱可视化。
---

# Local Graph - 本地知识库语义检索

## 核心功能

1. **语义搜索** - 输入自然语言查询，通过 embedding 相似度匹配找到最相关的笔记
2. **知识图谱** - 分析笔记间的链接关系，生成交互式可视化图谱
3. **自动更新** - 支持 watch 模式监控知识库变化

## 快速使用

### 语义搜索
```
python local-graph-run.py --search "查询内容"
```

### 生成知识图谱
```
python local-graph-run.py
```

### 带 LM Studio 配置
```bash
python local-graph-run.py \
  --ollama-host "192.168.56.1:1234" \
  --lmstudio-key "sk-lm-xxx" \
  --search "查询内容"
```

## 配置说明

- 知识库路径：`C:\Users\rog\知识库`
- 输出目录：`C:\Users\rog\知识库\graphify-out`
- Embedding 模型：`text-embedding-nomic-embed-text-v1.5@f16`（LM Studio）
- 默认 LLM 主机：`192.168.56.1:1234`

## Agent 使用指南

当用户提出以下类型的需求时，自动使用本 skill：

1. **语义检索需求** - "搜索知识库"、"查找相关内容"、"RAG检索"
2. **知识图谱需求** - "生成图谱"、"可视化知识库"、"分析笔记关联"
3. **embedding 相关** - "更新embeddings"、"重新索引"

## 执行流程

1. 优先使用缓存的 embeddings（已生成则跳过计算）
2. 搜索结果按相似度排序，返回 top 5-10 条
3. 图谱生成后告知用户输出路径

## 注意事项

- Embeddings 已缓存时搜索速度很快（<1分钟）
- 首次运行或更新笔记后需要重新计算 embeddings
- LM Studio 必须运行在 `--ollama-host` 指定的主机