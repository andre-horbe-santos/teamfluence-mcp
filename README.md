# teamfluence-mcp

Unofficial MCP (Model Context Protocol) server for [Teamfluence](https://teamfluence.com) — connects AI agents to the Teamfluence REST API for LinkedIn social selling workflows.

Built as part of the [Koncepto](https://konceptogc.com) AI agent stack, running on [Hermes](https://hermes.konceptogc.com).

## Tools

| Tool | Description |
|------|-------------|
| `teamfluence_get_feed_posts` | Fetch team LinkedIn feed posts (last 7 days) |
| `teamfluence_get_post` | Fetch a specific post by ID or LinkedIn activity URN |
| `teamfluence_update_lead_status` | Activate or discard a lead |
| `teamfluence_set_lead_crm_id` | Set CRM ID and metadata on a lead |
| `teamfluence_add_to_campaign` | Add a LinkedIn profile to a campaign |
| `teamfluence_check_connection` | Check 1st-degree connection between team member and target |
| `teamfluence_get_company_leads` | Fetch all leads associated with a company |
| `teamfluence_get_post_leads` | Fetch leads who engaged with a specific LinkedIn post |

## Requirements

- Python 3.11+
- [uv](https://docs.astral.sh/uv/) (dependencies are installed automatically on first run)
- A Teamfluence account with Administrator or Teamspace Owner role
- A Teamfluence API key (from your [Profile page](https://my.teamfluence.app/profile))

## Setup

### 1. Get your credentials

- **API Key** — generate from your Teamfluence Profile page
- **Profile ID** — found in the URL at `https://my.teamfluence.app/profile`

### 2. Set environment variables

```bash
export TEAMFLUENCE_API_KEY=your_api_key_here
export TEAMFLUENCE_PROFILE_ID=your_profile_id_here
```

### 3. Add to your MCP client

**Hermes (`~/.hermes/config.yaml`)**
```yaml
mcp_servers:
  teamfluence:
    command: uv
    args:
      - run
      - --no-project
      - /path/to/server.py
    env:
      TEAMFLUENCE_API_KEY: ${TEAMFLUENCE_API_KEY}
      TEAMFLUENCE_PROFILE_ID: ${TEAMFLUENCE_PROFILE_ID}
```

**Claude Desktop (`claude_desktop_config.json`)**
```json
{
  "mcpServers": {
    "teamfluence": {
      "command": "uv",
      "args": ["run", "--no-project", "/path/to/server.py"],
      "env": {
        "TEAMFLUENCE_API_KEY": "your_api_key_here",
        "TEAMFLUENCE_PROFILE_ID": "your_profile_id_here"
      }
    }
  }
}
```

## License

MIT
