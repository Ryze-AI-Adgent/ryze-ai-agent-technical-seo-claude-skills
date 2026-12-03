# Security

## What this repository contains

The skills are written instructions. This repository also contains configuration, examples, validation scripts and an animation. The Ryze connector is hosted by Ryze AI at `https://connector.get-ryze.ai/mcp`.

## How access works

- In export mode, your AI agent and its provider handle the files under their terms.
- With the Ryze connector, you sign in and choose which workspaces the agent can access. Platform data passes through Ryze's server; see the [Ryze privacy policy](https://www.get-ryze.ai/privacy?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=readme_security_privacy).
- The skills change nothing on their own. On files they only read; with Ryze connected, Claude reads Google Search Console data and may submit a sitemap in Search Console, only after the user confirms that exact sitemap in the chat. Ryze's help splits the connector's tools into read-only tools and write or delete tools. The skills restrict how Claude uses these tools. Keep tool approval on in your agent, and set Ryze write and delete tools to Needs approval in Claude.

## Supported versions

Only the latest release is supported.

## Reporting a vulnerability

Please do not open a public issue for security problems. Use GitHub's **Report a vulnerability** button on the Security tab of this repository, or contact Ryze AI through [help.get-ryze.ai](https://help.get-ryze.ai/?utm_source=github&utm_medium=readme&utm_campaign=ryze-ai-agent-technical-seo-claude-skills&utm_content=readme_security_help). Describe the issue, the steps to reproduce it, the affected agent and its version, and the skill version.
