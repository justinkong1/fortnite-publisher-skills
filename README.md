# Fortnite Publisher

Use **Standard** for everyday Fortnite releases while someone is working in UEFN. Request **Full QA** when you want a playtest before submission.

| Workflow | Standalone Markdown | Installable skill |
| --- | --- | --- |
| Standard (default) | [Read or download Standard](markdown/fortnite-publisher.md) | [fortnite-publisher](plugins/fortnite-publisher/skills/fortnite-publisher/SKILL.md) |
| Full QA (opt in) | [Read or download Full QA](markdown/fortnite-publisher-qa.md) | [fortnite-publisher-qa](plugins/fortnite-publisher/skills/fortnite-publisher-qa/SKILL.md) |

Standard uses an existing private build and leaves game sessions untouched. If the intended build is unavailable, it reports what’s missing. Full QA checks for a safe test environment first. If testing is blocked, it stops before publishing.

## Get started

- **Business workspace** — Install [Fortnite Publisher](https://chatgpt.com/plugins/Plugin_5f14839fe9248191b67de248aa291614) once for both skills. Each teammate needs their own Epic permissions for the correct island.
- **Markdown only** — Open a standalone file above and download the raw file. It includes its checklists and manual media checks. If your client expects a skill folder, save the file as `SKILL.md` inside a folder named after that skill.
- **Local Codex** — Clone this repository and copy the two directories under `plugins/fortnite-publisher/skills/` into `~/.agents/skills/` (Windows `%USERPROFILE%\.agents\skills\`). Check for local edits before replacing an existing copy. Start a new chat and select the skill. The optional image checker uses Python and Pillow.

## Try a safe first run

> Use $fortnite-publisher to audit a fictional island with no private build. Leave all apps alone and do not submit anything.

> Use $fortnite-publisher-qa to plan multiplayer checks only. Do not launch a test or submit a release.

For a real release, specify the island, intended private build, approved artwork and whether to prepare or submit. Coordinate one person to submit each update.

## Update the skills

1. Work on a branch. Edit the source under [skills](plugins/fortnite-publisher/skills). Keep the two copies of `references/release.md` and `scripts/check_media.py` in sync so each skill can be installed independently.
2. Run `python tools/export_markdown.py` to refresh both standalone files. Run `python tools/export_markdown.py --check` to verify them without writing.
3. Review the diff and include the regenerated files in your pull request. Keep credentials, personal contact details, release history, island codes and game files out of Git.
4. Merge reviewed changes to `main`. Once linked, ChatGPT checks this branch daily. Local copies installed by hand still need a manual refresh.

## Workspace sync

The [marketplace](.agents/plugins/marketplace.json) points to the existing Fortnite Publisher plugin. Only files under [plugins/fortnite-publisher](plugins/fortnite-publisher) are part of the plugin. Edit the skill sources there. The files in `markdown/` are standalone exports.

For the initial connection, a workspace admin opens [Admin Console](https://admin.openai.com/), selects the intended workspace, and chooses **Plugins → Add → Import marketplace**. Use the settings below.

| Setting | Value |
| --- | --- |
| Source | `https://github.com/justinkong1/fortnite-publisher-skills` |
| Path | Leave empty |
| Branch | `main` |

Authorize GitHub, verify the import report and confirm that the existing plugin retains its team access. After migration, use GitHub for future updates. For an urgent change, choose **Plugins → Marketplaces → Fortnite Publisher Skills → Sync now** and check the report. Review every change before merging, including any new marketplace entries. A public fork or unmerged pull request does not change the workspace.

See [OpenAI’s GitHub sync guide](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github) for access, recovery and migration details.
