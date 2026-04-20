# GitNexus Commands Reference

## Core Commands

```bash
# Analyze current repo (most common)
npx gitnexus analyze

# Analyze specific path
npx gitnexus analyze /path/to/repo

# Force full re-index (no incremental)
npx gitnexus analyze --force

# Auto-generate skills based on code community patterns
npx gitnexus analyze --skills

# One-time MCP setup
npx gitnexus setup

# Start local server (enables bridge mode)
npx gitnexus serve

# Show all commands
npx gitnexus --help
```

## MCP Integration

```bash
# Configure MCP for your editor
npx gitnexus setup

# MCP connects Claude Code/Cursor/Codex/OpenCode to the knowledge graph
# After setup, AI agents can query:
# - "Find all callers of function X"
# - "What will break if I modify X?"
# - "Show call chain from entry point"
```

## Editor Support Matrix

| Editor | MCP | Skills | Hooks |
|--------|-----|--------|-------|
| Claude Code | ✅ | ✅ | ✅ (Pre/Post Tool) |
| Cursor | ✅ | ✅ | ❌ |
| Codex | ✅ | ✅ | ❌ |
| Windsurf | ✅ | ❌ | ❌ |
| OpenCode | ✅ | ✅ | ❌ |

## Web UI Mode

No installation needed - open https://gitnexus.vercel.app

- Drag & drop GitHub URL or ZIP
- Get interactive knowledge graph
- Built-in RAG chatbot for code exploration

**Bridge mode**: After `gitnexus serve`, Web UI auto-detects local server → browse CLI-indexed repos without re-indexing.

## Language Support

Currently supports:
- TypeScript
- Python
- Java
- (Expanding)

## What Gets Indexed

From each codebase, GitNexus extracts:
- Function definitions and calls
- Import/export relationships
- Class inheritance and interfaces
- Entry points and call chains
- Functional clusters (by cohesion scoring)
