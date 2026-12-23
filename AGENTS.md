# agents working with maku

this file provides context for any ai agent (claude, cursor, copilot, etc.) working in a project where maku is available.

## what maku is

maku is a cli that gives agents access to:

1. **hundreds of ai apps** — image generation (gpt-image, reve, pruna), video (veo, seedance), audio (tts, music), llms (claude, gemini), search (tavily, exa), 3d, and more
2. **knowledge system** — persistent memory that survives across sessions. save observations, concepts, skills, references
3. **skill registry** — reusable agent workflows. search, install, publish
4. **mcp connectors** — connect to any mcp-compatible service through the platform

## when to use maku

- **generating media**: `maku app search "image"` → `maku app run openai/gpt-image-2 --input '{"prompt": "..."}'`
- **remembering something**: `maku know create - --name finding --type observation <<< "learned X"`
- **looking for a workflow**: `maku skill search "deploy"` or `maku suggest "how to do X"`
- **connecting to services**: `maku mcp connect slack` → `maku mcp run slack send_message`
- **web search / research**: `maku app run tavily/search --input '{"query": "..."}'`

## output format

- tty mode: human-readable, colored output
- piped/`--json`: structured json, safe for parsing
- always use `--json` when you need to process output programmatically

## conventions

- app inputs are always json (`--input` flag or file path)
- knowledge types: `skill`, `concept`, `observation`, `reference`, `preference`
- skill names follow `namespace/name` format
- apps follow `owner/app-name` or `owner/app-name@version` format

## error handling

maku exits non-zero on failure with a descriptive error message. common issues:
- not authenticated → `maku login`
- app not found → check spelling, try `maku app search`
- invalid input → use `maku app sample` to generate valid input schema
