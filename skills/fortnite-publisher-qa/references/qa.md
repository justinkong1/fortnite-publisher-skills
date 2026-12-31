# Private QA checklist

## Before editing

Use a verified idle test environment. Identify project descriptor and unambiguous target through project bindings and tool capabilities. Confirm that any MCP connection points to the intended host and island. Do not use remembered session IDs. Recheck for activity before a session launch, save, push, game start or stop. If a new conflict appears, pause safely. Avoid focus and input on the user's development machine.

Capture a recoverable snapshot outside the project or verify a source control checkpoint before authorized fixes. Inspect dirty state and preserve unrelated work. Prefer checks without modifications. Record the source revision, relevant asset changes, last known test, and actual available clients. Respect plan-only and audit-only scope.

## Exercise the game

1. Review the changed gameplay and intended rules. Compile Verse and check editor validation, broken references, disabled or experimental devices, accidental test hooks and memory. Resolve in-scope blockers when repair is requested. Recompile after edits.
2. Launch a private session only on the verified target. Wait for its connected and in-game states. Run a baseline match and a repeat cycle or relevant transition. Observe runtime logs and actual client behavior. Record which tests pass, fail, are inapplicable or remain untested.
3. For team combat check pre-game countdown and deployment, spawn safety and facing, loadout selection, movement, healing, eliminations, respawn damage before and after immunity, early firing, AI fill and replacement, objectives, team transitions, scoring and victory. Exercise only mechanics the island has. For other genres derive equivalent entry, core loop, failure, reward and replay checks.
4. Inspect representative camera angles, interiors, distant geometry, glare, clipping, HUD readability and audio changes. For multiplayer verify player count and client roles. Bots cannot establish human PvP balance. Do not claim other platforms were tested from one PC. Use sandbox currency or mocks only for purchases and resets. Never alter real accounts, balances or live saves to test.
5. For bugs record reproducible steps and evidence. Apply only authorized scoped fixes. Reproduce again after the change, check nearby regressions, and identify any unverified behavior. Do not publish if required tests are missing or a blocking error persists.

## Clean release

Remove only diagnostic hooks, forced inputs and fixtures created for this run. Verify no temporary code remains, rebuild and smoke-test the clean revision. End only test sessions created for this task when appropriate. Do not stop an existing user session.

When publishing or creating a private version is authorized, use the current UEFN publishing flow to create or identify the matching clean private version and verify its actual memory result. Preserve localization settings. Capture the private code and reconcile it with Creator Portal. Repeat affected checks if content changes after testing. Report the exact tested version, coverage, fixes and remaining risks. Continue in references/release.md only within the requested scope.
