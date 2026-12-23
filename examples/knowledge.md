# knowledge management

maku's knowledge system gives agents persistent memory across sessions. save discoveries, patterns, references — anything worth remembering.

## types

| type | use for |
|------|---------|
| `observation` | things you noticed or learned |
| `concept` | mental models, explanations |
| `skill` | reusable workflows with steps |
| `reference` | links to external resources |
| `preference` | user preferences, style choices |

## saving knowledge

```bash
# from stdin (quick observations)
echo "react server components can't use useState" | maku know create - --name rsc-no-state --type observation

# from a file
maku know create ./api-patterns.md --type concept

# from a directory (skills with multiple files)
maku know create ./my-workflow/ --type skill

# with explicit metadata
maku know create ./notes.md --name deployment-checklist --type reference
```

## searching

```bash
# semantic search
maku know search "error handling patterns"
maku know search "react hooks"

# list by type
maku know list --type skill
maku know list --type observation

# get full details
maku know get myteam/deployment-checklist
```

## agent usage

agents can use knowledge to build context:

```bash
# before starting work, check what's known
maku know search "auth middleware" --json

# after discovering something, save it
maku know create - --name finding --type observation <<EOF
the auth middleware caches tokens for 5 minutes.
invalidation requires a redis pub/sub message.
EOF
```

## knowledge in the claude code plugin

with the [maku-ai/skills](https://github.com/maku-ai/skills) plugin installed, knowledge is automatically:

- searched on every prompt (via the suggest hook)
- captured from sessions (via the stop hook with haiku evaluation)
- deduplicated before saving (via the knowledge-curator agent)
