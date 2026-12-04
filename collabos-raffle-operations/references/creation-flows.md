# CollabOS creation flows

Use only the section matching the provider routing in `SKILL.md`, plus the common checks below. Labels may change: verify visible controls rather than forcing a stale sequence.

## Common configuration checks

1. Verify the signed-in account, workspace access, connected provider, and exact community-specific template. Select the existing project by name and official X identity. If adding a missing project is necessary for the authorized operation, check duplicates and enter only verified facts; never invent logos, dates, contracts, or URLs.
2. Use **Import project instructions** where available, then compare its preview and applied values to the manager's pasted text. Correct extraction mistakes, especially dropped underscores, omitted requirements, chains, and URLs.
3. Add one row per intended raffle under each requested community. Choose provider first, template second, then final spots and timing. Provider changes clear templates/extra requirements; templates can reset fields. Recheck after changing either. Do not edit the saved templates.
4. Preserve community-specific entry restrictions. Apply project follows and post actions to every intended raffle while keeping template requirements. Keep public information public and private information private. Do not claim external tasks or unverified likes have been verified.
5. Review totals excluding reserved spots, allocation labels, wallet/chain, duration/deadline and timezone, winner delivery information, auto-announcement, and auto-finalization. Keep saved defaults unless the request changes them. A creation action may trigger configured product announcements.
6. If the requested allocation, timing, privacy, or requirement is unsupported, report the specific mismatch before launching the affected row. Do not silently weaken requirements, change allocation, or switch providers.

## CollabOS Native

Open the **CollabOS Native** card, which leads to `/raffle-operations`.

- Select project and requested communities; add the requested community templates/raffle rows.
- Select templates before setting final winner counts. Set GTD, FCFS, or WL allocation explicitly; a template name is not the allocation.
- For mixed allocations leave global allocation on **Use template** where applicable and configure each row. Avoid global visibility overrides that expose a restricted raffle.
- Set per-row duration/closing settings. Recheck every row after a global change; an already overridden row may keep its own deadline.
- Apply project X requirements, Discord membership checks, wallet family/chain, and public/private winner instructions, including Direct to contract when requested and supported. Keep allocation separate from draw mechanics.
- Inspect the final review, create the operation, and verify each result. Use Native operation history/recovery for failed or uncertain Native rows; preserve successful ones.

## Alphabot

Open **Alphabot** at `/raffle-operations/create/alphabot`. The builder uses **Build → Review → Results**; a saved operation and provider publication are separate stages.

- Choose the project and communities with an available Alphabot connection. Each uses its own saved Alphabot Team connection and Alphabot template, not Native templates.
- Add multiple raffle rows per community when requested. Choose each exact Alphabot template, then winner allocation, raffle type, chain, and closing settings. Current UI states that private Alphabot raffles are unavailable: do not promise a private raffle.
- Apply global project X follows/post actions and any supported per-row provider requirements. Verify template requirements and overrides in the review.
- Use Review to obtain the compatibility/preflight result. Resolve blocking errors without dropping requirements. Saving from Review records the operation; it does not alone publish provider raffles.
- In Results, inspect publication availability and follow the visible publication controls to publish the authorized rows. If publishing is gated, paused, or unavailable, report the saved state rather than claiming launch. Do not change administrative release controls to force it.

## Multi-Provider (including Tessera-only)

Open **Multi-Provider** at `/raffle-operations/create/multi-provider`. It uses the same **Build → Review → Results** stages and separate save/publication behavior as Alphabot.

- Select all requested communities for this project. Explicitly set the provider on each raffle row from the request/profile; do not accept an automatically selected provider without checking it.
- Use Native templates for Native rows, Alphabot templates for Alphabot rows, and Tessera team templates for Tessera rows. The same community may have multiple rows; this does not imply all rows use the same template or provider.
- Native rows have their own duration in hours. Alphabot exposes its own raffle type and closing controls. Tessera rows use **Closing date and time**, wallet settings, winner spots, and a Tessera team template. Interpret local times using the actual browser timezone and verify the exact deadline/timezone shown in Review against the manager's intended timezone.
- Publishing Tessera makes it live immediately. Do not describe it as scheduled for a future start or invent a delayed-start control.
- Recheck global project requirements across every provider. A shared field does not guarantee identical provider capability; inspect compatibility results and provider-specific review details.
- Review, save, then publish through the available controls. Verify every row independently; one provider succeeding does not establish that the whole operation succeeded.

## Results and recovery for Alphabot / Multi-Provider

Results distinguish created, pending, failed, and needs-review items. Rate-limited items may remain queued and resume automatically only when the product indicates publishing and automatic resumption are enabled. Do not duplicate queued work or promise an automatic resume when it is paused.

Retain the operation ID/URL in `brief.md`. Refresh the same operation/status before deciding what to retry. Use supported item recovery only for confirmed failures; a needs-review or uncertain response requires checking the existing provider result, not recreating it. A failed Native item with a Native batch link may direct recovery to Native operations.

Collect **Copy all links** from publication results. Reconcile confirmed links with successful rows and report pending, failed, or uncertain rows separately. A returned URL alone does not prove a scheduled raffle is already live.
