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

1. **Agent's built-in browser:** Use CollabOS inside the agent; use Discord web there too when needed. Hosted/cloud browsers are supported when available.
2. **Your local browser:** Use your chosen browser/profile for CollabOS and any source or destination websites you authorize.
3. **Desktop apps plus browser:** Use Discord desktop and your chosen browser for CollabOS.

The agent needs browser-control or computer-use tools; this skill does not supply them. Sign in securely to your own accounts. Your CollabOS account needs raffle-creation permission and Raffle Operations access in the intended workspace. Never put passwords, session tokens, or private keys in the skill or installation prompt.

### Use

Give the agent your community, saved template names, allocation types, spot counts, and duration. Project instructions can come from X, Discord, a document, or anywhere else.

#### Paste instructions into the AI chat

> Use your built-in browser for CollabOS. Run this project for [community]: 5 GTD spots using [first saved template name] and 15 GTD spots using [second saved template name], for 24 hours. Here are the project instructions copied from X: [paste instructions].

No Discord login is required for this workflow. After launching, the agent uses **Copy all links** and returns the links in your AI chat automatically.

#### Let the agent read Discord

Sign in to Discord through your agent's browser or authorize your preferred Discord app. Then supply a message link:

> Read the project instructions at [Discord message link]. Run 10 GTD spots for [community] using [saved template name], for 24 hours.

Or identify the conversation and project:

> Read the latest instructions for [project] in [Discord conversation]. Run 10 GTD spots for [community] using [saved template name], for 24 hours.

The agent asks if the relevant conversation or project is ambiguous. You can also supply an X post or project-document link; if the source is inaccessible, paste the instructions instead.

#### Where the links go

**By default, all created raffle links come back to you in the AI chat.** You do not need to ask the agent to copy them. Reading instructions from Discord or X does not automatically authorize posting there.

To send them elsewhere, add an explicit destination:

> Copy all links and send them to [destination Discord chat].

If the source Discord chat is unambiguous, you can say “send the links back to the source Discord chat.” Without access to the requested destination, the agent returns the links to you and reports that external delivery is incomplete.

#### Multiple communities on CollabOS Native

List each community separately, with its saved template names, allocation types, spot counts, and duration:

> Use your built-in browser. Run the project from [Discord message link] on CollabOS Native for [Community A]: 5 GTD spots using [A's first saved template] and 15 GTD spots using [A's second saved template], for 24 hours. For [Community B]: 10 GTD spots using [B's saved template], for 48 hours. Copy all created links and send them to [destination Discord chat].

Template names belong to their community; the agent must not assume that different communities share the same templates. Specify the duration per raffle if raffles within one community need different closing times.

#### Requests involving multiple providers

Specify the provider for each community, along with the allocation and duration. For example:

> Run the project from [Discord message link] for [Community A] on Alphabot: 10 GTD spots for 24 hours; [Community B] on Tessera: 20 FCFS spots for 48 hours; and [Community C] on CollabOS Native: 5 GTD spots using [C's saved template] for 24 hours. Send all successful raffle links to [destination Discord chat].

**Current scope:** This example shows how to express a multi-provider request. The published skill currently covers CollabOS Native only; Alphabot and Tessera execution guidance has not been added yet. The agent must explain that limitation rather than substitute providers or claim the skill supports them. A multi-provider workflow also requires management access and the relevant provider connection for each community.

Replace template names, allocations, sources, and destinations with your actual setup. Only sign in to the services needed for your chosen workflow.

This skill covers creation and launch. It does not draw winners or submit winner sheets. Basic file checks have been performed; compatibility depends on the agent and has not been verified across every product.
