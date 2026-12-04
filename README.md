# CollabOS Skills

Reusable instructions for AI agents helping community managers operate [CollabOS](https://www.collabos.app/).

## Raffle Operations

[Read the skill](collabos-raffle-operations/SKILL.md).

Create raffles through CollabOS Native, Alphabot, or Multi-Provider Raffle Operations. The agent remembers each manager's communities and templates in private files, checks allocations and requirements, verifies publication, and returns the raffle links in the AI chat.

### Install

Give your agent [this skill folder](https://github.com/Brainerai/collabos-skills/tree/main/collabos-raffle-operations) and say:

> Install the CollabOS Raffle Operations skill from this GitHub folder using your supported skill installer. Then help me set up my private Brain folder.

Install the complete folder, including `assets` and `references`. Installation support varies by agent. If GitHub installation is unavailable, download the folder and follow your agent's custom-skill instructions.

### Access options

1. **Agent's built-in browser:** Open CollabOS inside the agent. A hosted/cloud browser is an option when supported.
2. **Your local browser:** Use your chosen browser and profile for CollabOS.
3. **Computer use:** Control CollabOS in your browser through supported desktop tools.

The agent must have tools to operate the browser; signing in provides account access but does not add those tools. Sign in securely using the agent's supported user sign-in flow. Your account needs management permission and the relevant provider connections. Never put passwords, cookies, tokens, or private keys in chat or memory files.

The skill does not operate personal Discord accounts. Paste instructions copied from Discord, X, or elsewhere into your AI chat. The agent returns raffle links there for you to post manually. This follows [Discord's guidance on automated user accounts](https://support.discord.com/hc/en-us/articles/115002192352-Automated-User-Accounts-Self-Bots). CollabOS's existing Discord connections, entry requirements, and configured announcements still work normally.

### First-time setup

The agent asks which communities you manage, which providers they use, and their exact saved template names. It verifies what it can in CollabOS and confirms your setup. You can also save timezone, duration, browser, and workflow preferences; optional defaults can stay unset.

It creates a private persistent folder outside the installed skill and public repository:

```text
Brain/
  AGENTS.md   Operating and memory rules
  me.md       Your confirmed community setup and preferences
  ignore.md   Explicit instructions about what not to do
  brief.md    Run history, verified links, and unfinished work
```

Existing files are preserved. Skill updates do not replace your private profile. The agent loads these files in a new chat and reuses that context as you work, reloading when context is lost or files change elsewhere. Tell a new chat where your Brain lives if it cannot find it. File memory requires persistent file access; the skill cannot guarantee that every agent provides it.

Lasting corrections go into your profile or exclusions. One-run exceptions stay in the run history. This is reusable saved context, not model training. Before retrying unfinished work, the agent checks the actual operation results to avoid duplicate raffles.

### Run raffles

Paste the project instructions and specify each community's templates, allocation, spots, and timing. Once configured, saved preferences fill in known details, and the agent asks only about material gaps. Template names below are placeholders, not universal community templates.

**One Native community:**

> Run this project for [Community A] on CollabOS Native: 5 GTD spots using [A's first template] and 15 FCFS spots using [A's second template], for 24 hours. Project instructions: [paste text].

**Multiple Native communities:**

> Run this project for [Community A]: 5 GTD spots using [A's template], for 24 hours; and [Community B]: 10 GTD spots using [B's template], for 48 hours. Both use Native. Instructions: [paste text].

**Alphabot:**

> Run this project for [Community A] on Alphabot: 10 GTD spots using [A's Alphabot template], for 24 hours. Instructions: [paste text].

**Multiple communities and providers:**

> Run this project for [Community A] on Alphabot: 10 GTD spots using [A's Alphabot template], for 24 hours; [Community B] on Tessera: 20 FCFS spots using [B's Tessera template], closing at [date/time/timezone]; and [Community C] on Native: 5 GTD spots using [C's Native template], for 24 hours. Instructions: [paste text].

All-Native runs use the Native card. All-Alphabot runs use Alphabot. Any Tessera or mixed-provider run uses Multi-Provider automatically. Counts, deadlines, and provider-specific settings must be supported by the selected provider; the agent flags mismatches before publishing.

**Personalize your workflow:**

> For [Community A], remember that [template name] is our community template and our usual duration is 24 hours. Do not use [other template] for this community.

**Override for one run:**

> For this run only, use 48 hours instead of our saved duration.

The agent returns all verified successful raffle links automatically, grouped by community/provider, and reports unfinished rows separately. It does not send messages through your personal Discord account. This skill covers creation and publication, not drawing winners or submitting winner sheets.

The workflow is checked against CollabOS's creation interface code. Package checks do not establish compatibility with every agent or verify a live launch on every provider.
