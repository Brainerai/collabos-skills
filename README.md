# CollabOS Skills

Reusable instructions for AI agents helping community managers operate [CollabOS](https://www.collabos.app/).

## Raffle Operations

[Read the skill](collabos-raffle-operations/SKILL.md).

Create CollabOS native raffles from project instructions, using each community's saved templates. Review allocations and requirements, verify launch results, and share the created links when requested.

### Install

Give your AI agent the GitHub link to the `collabos-raffle-operations` folder and ask:

> Install the CollabOS Raffle Operations skill from this GitHub folder using your supported skill installer.

The folder contains `SKILL.md`. Installation support and locations vary by agent. If your agent cannot install from GitHub, download the folder and follow its custom-skill instructions.

### Access options

1. **Agent's built-in browser:** Use CollabOS and Discord web inside the agent. Hosted/cloud browsers are supported when available.
2. **Your local browser:** Use your chosen browser/profile for both websites.
3. **Desktop apps plus browser:** Use Discord desktop and your chosen browser for CollabOS.

The agent needs browser-control or computer-use tools; this skill does not supply them. Sign in securely to your own accounts. Your CollabOS account needs raffle-creation permission and Raffle Operations access in the intended workspace. Never put passwords, session tokens, or private keys in the skill or installation prompt.

### Use

> Use your built-in browser. Run the project in this Discord message for my workspace: 5 GTD spots using [first saved template name] and 15 GTD spots using [second saved template name]. Use the project's stated duration. Copy all links and send them back to this conversation.

Replace the template names and allocations with your community's actual setup. Managers can supply pasted instructions instead of granting Discord access. Without destination-chat access, the agent returns the links to the manager.

This skill covers creation and launch. It does not draw winners or submit winner sheets. Basic file checks have been performed; compatibility depends on the agent and has not been verified across every product.
