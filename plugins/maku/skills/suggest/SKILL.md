---
name: suggest
description: "Search skills, knowledge, and apps in one shot — find the best tool for any task"
allowed-tools: Bash(maku suggest *)
metadata:
  internal: "true"
---

## Suggest

Search across skills, knowledge, and apps at once. Returns 3 apps, 3 knowledge entries, and 3 skills by default.

```bash
maku suggest "query"
```

### Filter by category

```bash
maku suggest app "query"
maku suggest skill "query"
maku suggest knowledge "query"
```

### Examples

```bash
maku suggest "generate a logo"
maku suggest app "text to speech"
maku suggest skill "web search API"
maku suggest knowledge "deployment"
```
