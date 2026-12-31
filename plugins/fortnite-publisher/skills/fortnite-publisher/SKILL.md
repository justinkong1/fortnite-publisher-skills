---
name: fortnite-publisher
description: Default for Fortnite or UEFN publishing, updates, resubmissions, private build readiness, Discover thumbnails, descriptions, moderation and release status. Use for "publish my island", "publish without testing" and release audits. Uses Creator Portal and existing builds only. Explicit playtest or gameplay repair requests belong to fortnite-publisher-qa.
---

# Fortnite Publisher - Standard

Use this as the default when a user wants to publish a Fortnite game. Treat "publish the update", "ship it", "check release readiness" and listing edits as Standard. Even when both skills are loaded, an instruction to avoid testing or interruption takes priority. Never upgrade to QA on your own.

## Protect the developer's session

- Do not launch, activate, inspect through editor commands, connect to, switch, compile, save, push, restart or close UEFN, Fortnite, Epic Launcher or a live session. Do not start a memory calculation or create a new build. Do not modify game files or project settings.
- Work from an eligible existing private version. Use a supported publishing connector or a dedicated background Creator Portal tab. Avoid OS-level input, tab takeovers, focus changes, native pickers and clipboard changes while someone is working. If only a foreground workflow is available, prepare the package offline and identify the exact remaining action. Do not interrupt work.
- Use only project files clearly associated with this release, supplied uploads, previous test reports and approved read-only sources. Do not crawl unrelated user folders. A portal snapshot may predate unuploaded edits. Never call those edits included without build evidence.
- If no matching private version exists, eligibility requires UEFN, or a step depends on someone else's logged-in machine, finish every available independent check, draft copy and media mapping, then report the blocker. Do not silently ship an older version, skip a requested test or claim a playtest ran.

## Execute the request

1. Resolve the island and intended action from the current request. Status, plans, audits and preparation are read-only. Listing edits alone do not authorize submitting a release. An explicit publish or resubmit request authorizes the specified release, subject to applicable approval rules. If the user explicitly asks for playtesting, use Full QA only if it is available and safe. Otherwise explain that limitation.
2. Follow [the release workflow](references/release.md). Use the media helper only if the assets are accessible. A request to check status needs just the identification and status steps.
3. Report the exact island, selected version, changed and retained fields, outstanding checks, publication setting, timestamp and portal link when available. Label QA "No playtest in this run". Attribute prior test evidence to its build. Distinguish private upload, pending review, approved, scheduled, live and rejected.

For a new island with no portal build, return a prepared listing and the missing build requirement. Do not open an editor to complete it.
