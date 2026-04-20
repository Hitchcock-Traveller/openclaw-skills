---
name: product-manager-skills
description: |
  Product-Manager-Skills - 47个经过实战检验的PM技能 + 6个命令工作流。
  基于 Teresa Torres、Geoffrey Moore、Amazon、MITRE 等顶级产品管理框架。
  触发词：PRD、用户故事、优先级、JTBD、Discovery、用户旅程图、产品策略、机会解决方案树、问题框架画布、Lean UX Canvas、SaaS财务指标等。
tags: [product-management, pm, strategy, discovery, prioritization, jtbd, user-story, prd, roadmap, lean-ux]
---

# Product Manager Skills (产品经理技能库)

**47个经过实战检验的PM技能 + 6个命令工作流**

这是一个全面的产品经理技能库，帮助你和你的 AI agent 学习专业级别的产品管理工作。

## 核心 Philosophy

**ABC — Always Be Coaching** 是核心原则。每个 skill 都应该让使用者结束时比开始时懂得更多。

## 技能分类

### 🧩 Component Skills (组件技能) - 回答特定问题

| 技能 | 用途 |
|------|------|
| `problem-statement` | 定义问题陈述 |
| `positioning-statement` | 创建定位声明 |
| `opportunity-solution-tree` | 机会解决方案树 |
| `customer-journey-map` | 客户旅程图 |
| `lean-ux-canvas` | Lean UX 画布 |
| `problem-framing-canvas` | 问题框架画布 |
| `recommendation-canvas` | 推荐画布 |
| `storyboard` | 故事板 |
| `tam-sam-som-calculator` | TAM/SAM/SOM 计算器 |
| `saas-economics-efficiency-metrics` | SaaS 经济效率指标 |
| `saas-revenue-growth-metrics` | SaaS 收入增长指标 |
| `finance-metrics-quickref` | 财务指标速查 |
| `pol-probe` | POL 探测 |
| `pestel-analysis` | PESTEL 分析 |
| `epic-hypothesis` | Epic 假设 |
| `acquisition-channel-advisor` | 获客渠道顾问 |
| `feature-investment-advisor` | 功能投资顾问 |
| `ai-shaped-readiness-advisor` | AI 形态就绪顾问 |
| `context-engineering-advisor` | 上下文工程顾问 |

### 🎯 Interactive Skills (交互式技能) - 多轮对话

| 技能 | 用途 |
|------|------|
| `jobs-to-be-done` | JTBD 框架 - 理解用户真正想完成什么 |
| `prioritization-advisor` | 优先级顾问 - 选择合适的优先级方法 |
| `discovery-process` | 发现流程 - 从问题定义到决策 |
| `discovery-interview-prep` | 发现访谈准备 |
| `user-story-mapping` | 用户故事映射 |
| `user-story-splitting` | 用户故事拆分 |
| `epic-breakdown-advisor` | Epic 分解顾问 |
| `prd-development` | PRD 开发 |
| `roadmap-planning` | 路线图规划 |
| `product-strategy-session` | 产品策略会议 |
| `positioning-workshop` | 定位工作坊 |
| `customer-journey-mapping-workshop` | 客户旅程映射工作坊 |
| `user-story-mapping-workshop` | 用户故事映射工作坊 |
| `business-health-diagnostic` | 业务健康诊断 |
| `company-research` | 公司研究 |
| `product-sense-interview-answer` | 产品感知面试回答 |
| `pol-probe-advisor` | POL 探测顾问 |
| `skill-authoring-workflow` | 技能创作工作流 |

### 🔄 Workflow Skills (工作流技能) - 端到端流程

| 技能 | 用途 |
|------|------|
| `user-story` | 用户故事 - 从需求到故事 |
| `press-release` | 新闻稿 -  announcement驱动开发 |
| `eol-message` | 生命周期结束消息 |
| `workshop-facilitation` | 工作坊主持 |
| `director-readiness-advisor` | 总监就绪顾问 |
| `vp-cpo-readiness-advisor` | VP/CPO 就绪顾问 |
| `executive-onboarding-playbook` | 高管入职 playbook |
| `altitude-horizon-framework` | 高度/视野框架 |

## 常用场景

### 1. 用户想做一个"更智能的报表功能"

```
> use jobs-to-be-done

不要直接给方案。帮我判断这句话背后的 job 是什么：
"我想做一个更智能的报表功能。"

按以下结构输出：
1. 用户真正想完成的任务
2. 现在卡住的地方
3. 哪些是 solution，哪些才是 job
4. 还缺哪些信息
```

### 2. 有一堆需求要排优先级

```
> use prioritization-advisor

我们有5个候选需求：
1. 报表导出优化
2. 权限细化
3. AI 自动摘要
4. 首页改版
5. 审批流简化

背景：
- 产品还在找 PMF
- 团队 6 个人
- 过去两周流失客户主要抱怨上手成本高
- 老板最近很想推 AI 功能

不要直接给我打分表。先判断我们现在更适合用什么优先级方法。
```

### 3. 新用户流失高，但不知道原因

```
> use discovery-process

我们怀疑"新用户 7 天内流失高"不是 onboarding 文案的问题，
而是他们在第一次导入数据时就没有建立起成功预期。

请先带我走 discovery：
1. 这个问题该怎么 framing
2. 我们现在最关键的假设是什么
3. 先访谈哪些用户最有信息量
4. 访谈提纲怎么写
5. 如果证据支持/不支持这个假设，下一步该怎么决策
```

## 快速参考

### 技能文件位置

所有技能都在 OpenClaw 的 `product-manager-skills` 子目录中：
```
C:\Users\rog\.openclaw\product-manager-skills\skills\<skill-name>\SKILL.md
```

### 可用命令

```
使用 jobs-to-be-done 框架
使用 prioritization-advisor 选择优先级框架
使用 discovery-process 进行发现流程
使用 problem-framing-canvas 框架问题
使用 product-strategy-session 进行产品策略会议
```

## 重要原则

1. **不要太快接受表面表述** - AI 容易把用户说的 solution 当成问题本身
2. **先问背景，再给框架** - 不同阶段、不同规模的团队需要不同的优先级方法
3. **输出判断，不只是文档** - 文档完整不等于问题想清楚了
4. **保持追问** - 不确定时要问，而不是猜

## 学习资源

- 完整入门：`C:\Users\rog\.openclaw\product-manager-skills\START_HERE.md`
- 平台指南：`C:\Users\rog\.openclaw\product-manager-skills\docs\Platform%20Guides%20for%20PMs.md`
- OpenClaw 集成：`C:\Users\rog\.openclaw\product-manager-skills\docs\Using%20PM%20Skills%20with%20OpenClaw.md`

## 来源

GitHub: [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills)
Stars: 3.1k | License: CC BY-NC-SA 4.0 | Version: v0.75
