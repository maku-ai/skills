---
name: apps
description: "Search and run hundreds of AI apps — image generation, video, TTS, web search, LLMs"
allowed-tools: Bash(maku app *)
metadata:
  internal: "true"
---

## Apps

```bash
maku app store                      # browse the public app store
maku app store search "query"       # search the store
maku app list                       # list your apps
maku app get <namespace/name>       # view app details and input schema
maku app run <namespace/name> --input '{"prompt":"..."}' --save output.png
```

### Examples

```bash
maku app run inferencesh/flux-1-1-ultra --input '{"prompt":"a cat astronaut"}' --save cat.png
maku app run inferencesh/veo-3 --input '{"prompt":"ocean waves at sunset"}' --save waves.mp4
maku app run inferencesh/tavily-search --input '{"query":"latest AI news"}'
```
