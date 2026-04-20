---
name: memento-skill-creator
description: |
  创建和优化技能技能。当用户想要从头创建新技能、更新或优化现有技能、运行评估测试技能性能、基准测试技能性能（带方差分析）、优化技能描述以获得更好的触发准确性时使用。
allowed-tools: [Command(bash)]
tags: [skill-creation, skill-improvement, evaluation, benchmarking]
---

# Skill Creator

A skill for creating new skills and iteratively improving them.

## Core Loop

- Decide what you want the skill to do and roughly how it should do it
- Write a draft of the skill
- Create a few test prompts and run the skill on them
- Help the user evaluate the results both qualitatively and quantitatively
- Rewrite the skill based on feedback
- Repeat until satisfied
- Expand the test set and try again at larger scale

## Creating a skill

### Capture Intent

Start by understanding the user's intent. The current conversation might already contain a workflow the user wants to capture.

Ask:
1. What should this skill enable Claude to do?
2. When should this skill trigger? (what user phrases/contexts)
3. What's the expected output format?
4. Should we set up test cases to verify the skill works?

### Write the SKILL.md

Based on the user interview, fill in these components:

- **name**: Skill identifier
- **description**: When to trigger, what it does. Include both what the skill does AND specific contexts for when to use it. Make descriptions a little "pushy" to ensure proper triggering.
- **compatibility**: Required tools, dependencies (optional)
- **the rest of the skill**

### Anatomy of a Skill

```
skill-name/
├── SKILL.md (required)
│   ├── YAML frontmatter (name, description required)
│   └── Markdown instructions
└── Bundled Resources (optional)
    ├── scripts/    - Executable code for deterministic/repetitive tasks
    ├── references/ - Docs loaded into context as needed
    └── assets/     - Files used in output (templates, icons, fonts)
```

### Progressive Disclosure

Skills use a three-level loading system:
1. **Metadata** (name + description) - Always in context (~100 words)
2. **SKILL.md body** - In context whenever skill triggers (<500 lines ideal)
3. **Bundled resources** - As needed (unlimited)

### Skill Writing Guide

#### Writing Style

Prefer using the imperative form in instructions.

**Defining output formats:**
```markdown
## Report structure
ALWAYS use this exact template:
# [Title]
## Executive summary
## Key findings
## Recommendations
```

**Examples pattern:**
```markdown
## Commit message format
**Example 1:**
Input: Added user authentication with JWT tokens
Output: feat(auth): implement JWT-based authentication
```

### Test Cases

After writing the skill draft, come up with 2-3 realistic test prompts — the kind of thing a real user would actually say.

Save test cases to `evals/evals.json`:
```json
{
  "skill_name": "example-skill",
  "evals": [
    {
      "id": 1,
      "prompt": "User's task prompt",
      "expected_output": "Description of expected result",
      "files": []
    }
  ]
}
```

### Running and evaluating test cases

1. **Spawn all runs** — with-skill AND baseline runs in the same turn
2. **Draft assertions** while runs are in progress
3. **Grade each run** — spawn grader subagent to evaluate assertions
4. **Aggregate into benchmark** — run aggregation script
5. **Launch the viewer** — show results to user for feedback

### Improving the skill

Based on user feedback:

1. **Generalize from the feedback** — don't overfit to specific examples
2. **Keep the prompt lean** — remove things that aren't pulling their weight
3. **Explain the why** — help the model understand reasoning
4. **Look for repeated work** — bundle common scripts into the skill

## Dependencies

- python-docx (for creating evaluation reports)
- subprocess (for running subagents)
