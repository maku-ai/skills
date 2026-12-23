# running ai apps

maku gives you access to hundreds of ai apps from your terminal. no api keys to manage per-provider — one `maku login` and you can run anything.

## image generation

```bash
# search for image models
maku app search "image"

# check what inputs a model needs
maku app get openai/gpt-image-2
maku app sample openai/gpt-image-2

# generate an image
maku app run openai/gpt-image-2 --input '{"prompt": "a neon city at night, cyberpunk style"}'

# or use other providers
maku app run reve/create --input '{"prompt": "a neon city at night, cyberpunk style"}'
maku app run pruna/p-image --input '{"prompt": "a neon city at night, cyberpunk style"}'

# upscale
maku app run pruna/p-image-upscale --input '{"image_url": "https://..."}'
```

## video generation

```bash
maku app search "video"

# text to video
maku app run google/veo-2 --input '{"prompt": "a timelapse of a flower blooming"}'

# image to video
maku app run seedance/seedance-2-i2v --input '{"image_url": "https://...", "prompt": "gentle camera pan"}'
```

## llms

```bash
maku app run anthropic/claude --input '{"prompt": "explain quantum computing in one paragraph"}'
maku app run google/gemini --input '{"prompt": "summarize this article", "context": "..."}'
```

## web search

```bash
maku app run tavily/search --input '{"query": "latest rust 2026 features"}'
maku app run exa/search --input '{"query": "best practices for go error handling", "num_results": 5}'
```

## audio

```bash
# text to speech
maku app run elevenlabs/tts --input '{"text": "hello world", "voice": "adam"}'

# music generation
maku app search "music generation"
```

## batch processing

```bash
# generate sample input, modify it, run
maku app sample openai/gpt-image-2 --save input.json
# edit input.json...
maku app run openai/gpt-image-2 --input input.json

# use jq to process results
maku app run tavily/search --input '{"query": "..."}' --json | jq '.results[].url'
```
