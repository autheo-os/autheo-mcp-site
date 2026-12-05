# Design log (DADA, Landing + Polish, lean; Adaptive)

## Traversal Plan / Frontier
Pages: Home, Tools, Deploy & change, Quickstart (split from one page). Frontier: landing graphic (done), tools filter (done), status table (done). Open: none blocking.

## Decision Records
1. Palette from the topic: dark ground with Autheo signal teal (DevHub), periwinkle (chain), amber (marketplace), coral (confirm gate), ΔE>30 between category hues.
2. Landing graphic: one composed figure (AI → MCP → three domains + confirm gate), counts computed from the catalog; mobile variant is a vertical form of the same figure. Measured: desktop bottom 733 of 800, mobile bottom 686 of 812, no sideways scroll, min text 12.3px.
3. Mobile hero drops eyebrow and lede so the graphic is complete in the first viewport; the lede remains on desktop.

## Panel Reports
Round 1 (self-run, lean): Krug probe — trace "autheo_devhub_deploy_git → preview → confirm" and name two touches (DevHub, confirm gate): pass. Debord claims check — "tested against couchflare.com" backed by live runs: pass. No repeats; stopped.

## Anchor Ledger
Krug (usability), Debord (claims), Cairo (measurement), MAYA (advanced/acceptable).

## Compliance Check
Run type Landing+Polish, mode Adaptive, lean. Skipped: independent critic subagents, Playwright e2e (replaced by `_src/check.py`). Open items: mobile checks on inner pages used an unreliable emulated width.
