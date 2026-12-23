# connectors (mcp)

maku connects to mcp servers through the platform — no local server setup needed. connect once, use tools from any session.

## available connectors

```bash
# list all available
maku mcp list

# search
maku mcp search "slack"
maku mcp search "github"
maku mcp search "database"
```

## connecting

```bash
# connect to a service (may require auth)
maku mcp connect slack
maku mcp connect github
maku mcp connect postgres --config '{"connection_string": "..."}'

# check status
maku mcp get slack

# disconnect
maku mcp disconnect slack
```

## using tools

```bash
# list tools on a connector
maku mcp tools slack
maku mcp tools github

# run a tool
maku mcp run slack send_message --input '{"channel": "#general", "text": "deployed v1.2.3"}'
maku mcp run github create_issue --input '{"repo": "org/repo", "title": "bug: ...", "body": "..."}'

# json output for piping
maku mcp run tavily search --input '{"query": "..."}' --json | jq '.results'
```

## in agent workflows

connectors are useful for agents that need to interact with external services:

```bash
# notify team about deployment
maku mcp run slack send_message --input '{"channel": "#deploys", "text": "v1.2.3 deployed to production"}'

# create a ticket for a found issue
maku mcp run linear create_issue --input '{"title": "fix: race condition in auth", "priority": 2}'

# fetch context from external systems
maku mcp run notion search --input '{"query": "onboarding docs"}' --json
```
