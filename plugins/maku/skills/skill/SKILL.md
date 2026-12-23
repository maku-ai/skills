---
name: skill
description: "Search, use, install, and publish skills from the Maku registry"
allowed-tools: Bash(maku skill *)
metadata:
  internal: "true"
---

## Skills

```bash
maku skill list                     # list your skills
maku skill search "query"           # search your skills
maku skill store                    # browse the public skill store
maku skill store search "query"     # search the store
maku skill use <namespace/name>     # fetch and print a skill (on-demand)
maku skill install <namespace/name> # install locally for your agent
maku skill get <namespace/name>     # view skill details
maku skill upload <path>            # publish a skill (dir with SKILL.md or single file)
```

Upload respects visibility — defaults to private. Change visibility on the platform.
Same name = new version. Identical content is skipped (dedup).
