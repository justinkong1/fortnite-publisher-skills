---
name: fortnite-publisher-qa
description: Full QA for a Fortnite island only when explicitly requested, such as "playtest then publish", "run full release QA" or "fix gameplay issues and publish". For ordinary publishing, listing edits, status checks, release audits or no-playtest requests use fortnite-publisher. Never interrupt active development.
---

# Fortnite Publisher - Full QA

Run gameplay QA only when the user requests testing, gameplay troubleshooting or this mode. A generic request to publish uses Standard. If the user says no testing, use the existing-build path in [the release workflow](references/release.md) without touching game tools. If the request is a plan, give a plan only. Never interpret testing alone as approval to submit.

## Isolation comes first

1. Identify the requested island and project, team, target host and any existing work. Use non-focusing, read-only process/window inventories, known session metadata and project information before any editor connection, command, activation or launch. Check that the target is uniquely identifiable and safe. An open editor may contain unsaved work. A disconnected session does not prove the editor is unused.
2. If any development or game session is active, unrelated, busy, has pending changes, or ownership is uncertain, leave it alone. A second editor on the same workstation is not isolation. Use a separately authorized idle test host if available. A session deliberately handed over for testing may be used only if no other work will be affected. Never force-close, hijack input, reopen a project, evict players or overwrite unsaved work.
3. With no verified safe environment, do the non-disruptive release checks and draft work, report "Live QA blocked" with the reason and stop before publishing. Do not silently downgrade a required test. ChatGPT without access to the target UEFN host can plan, review supplied evidence and prepare assets, but cannot attest to a live test.

## Test and release

- Follow [the live QA checklist](references/qa.md). Prefer the user's UEFN MCP bridge and approved project-specific tools. Use the editor UI only in a safe dedicated environment and only when needed. Recheck the session before each disruptive step. Pause if ownership changes.
- For readiness only, report results and stop before upload or submission unless requested. Use a clean private version matching the tested state for a requested release. A failed build, unresolved critical defect, unexpected project switch or unrun mandatory test blocks submission.
- Follow [the release workflow](references/release.md) for portal checks, media, disclosures and submission. Keep QA evidence separate from public copy. Include exact changes, remaining risks and the tested player count. Never equate a solo bot session with multiplayer validation.
