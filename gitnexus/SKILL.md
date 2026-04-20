---
name: gitnexus
description: Use when exploring unknown codebases, mapping code relationships, analyzing code impact, or setting up code knowledge graph for AI agents - provides CLI + MCP workflow for indexing repos and enabling deep code understanding in Claude Code, Cursor, Codex, and other AI coding tools
---

# GitNexus - Code Knowledge Graph Engine

## What It Does

GitNexus converts any codebase into a **knowledge graph** using Tree-sitter AST parsing. It maps all function calls, imports, class inheritance, and interfaces, then exposes this graph to AI agents via MCP protocol.

**Core capabilities:**
- Index codebase → knowledge graph (functions, calls, imports, inheritance)
- Group code by cohesion score into functional clusters
- Trace complete call chains from entry points
- **Impact analysis** before modifying any code
- Detect which processes will break from a function change
- Coordinate symbol renaming across multiple files
- Auto-generate codebase documentation from the graph

## When to Use

**Trigger signals:**
- "Explore this codebase"
- "Understand how X connects to Y"
- "What will break if I modify function X?"
- "Trace call chain from entry point"
- "Map all dependencies of this module"
- "Index this repo for AI understanding"
- "Set up MCP for code context"
- User mentions GitNexus

**Two modes:**

| Mode | Use Case | Command |
|------|----------|---------|
| **CLI + MCP** | Daily development (Claude Code, Cursor, etc.) | `npx gitnexus analyze` |
| **Web UI** | Quick exploration, demos | https://gitnexus.vercel.app |

## Quick Start

### 1. One-Command Setup (in repo root)

```bash
npx gitnexus analyze
```

This automatically:
1. Indexes the codebase
2. Installs agent skills
3. Registers Claude Code hooks
4. Generates `AGENTS.md` and `CLAUDE.md` context files

### 2. MCP Configuration (one-time)

```bash
npx gitnexus setup
```

Auto-detects editor and writes MCP config. Supported editors:
- **Claude Code**: Full support (MCP + Skills + Hooks)
- **Cursor**: MCP + Skills
- **Codex**: MCP + Skills
- **Windsurf**: MCP
- **OpenCode**: MCP + Skills

### 3. Browser Mode (no install)

Open https://gitnexus.vercel.app - drag & drop GitHub URL or ZIP file.

## Architecture

```
Codebase → [Tree-sitter AST] → [Graph Mapping] → [LadybugDB] → [MCP Server] → AI Agent
```

**Key files in project:**
- `ARCHITECTURE.md` - Package structure, index→graph→MCP flow
- `RUNBOOK.md` - Embedding generation, index expiration
- `GUARDRAILS.md` - Safety rules

## Common Commands

| Command | Purpose |
|---------|---------|
| `gitnexus analyze [path]` | Index or update repo |
| `gitnexus analyze --force` | Force full re-index |
| `gitnexus analyze --skills` | Auto-generate skill files based on code community |
| `gitnexus setup` | Configure MCP (one-time) |
| `gitnexus serve` | Start server for bridge mode |

**Run `gitnexus --help` for all commands.**

## Supported Languages

TypeScript, Python, Java, and expanding.

## Integration Deepness

**Claude Code** has deepest integration:
- PreToolUse hook: Auto-injects graph context before tool calls
- PostToolUse hook: Auto-re-indexes after commits

**Bridge mode**: Run `gitnexus serve`, Web UI auto-detects local server → browse CLI-indexed repos without re-uploading.

## For OpenCode Integration

OpenCode supports **MCP + Skills**. After running `npx gitnexus setup`:

1. GitNexus MCP server starts locally
2. OpenCode connects via MCP protocol
3. AI agent gains deep code context (call chains, dependencies, impact analysis)

This gives smaller models "large model level" code understanding without blind modifications.
