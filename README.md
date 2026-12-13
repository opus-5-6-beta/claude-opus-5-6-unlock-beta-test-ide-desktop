# opus-5-6-unlock-beta-test-ide-desktop

Desktop IDE channel profiler and **Python** telemetry harness for **Claude Opus Beta Canary (`opus-5.6` / `claude-opus-5-5` test tracks)** in **Claude Code**—managing `anthropic-beta` header toggles, extended thinking token budgets (`32K–64K`), multi-model fallback chains (`claude-opus-5-5`, `claude-fable-5-2`, `claude-sonnet-5-5`), and automated SVG/3D visual verification tasks.

> [!NOTE]
> Local IDE channel configuration builder and telemetry formatter for Claude Code workspaces using standard Anthropic API settings.

<p align="center">
  <img src="Screenshots/images1.png" alt="Claude Code official desktop and CLI branding" width="48%" />
  <img src="Screenshots/images2.png" alt="Claude Code iterative agent reasoning terminal card" width="48%" />
</p>

## Canary Header & Thinking Budget Profiler (Python)

- **Channel Configurator (`opus_beta_ide/canary_router.py`)** — builds clean Claude Code IDE `settings` manifests enabling beta header flags, validates fallback model IDs (`claude-opus-5-5`, `claude-fable-5-2`, `claude-sonnet-5-5`), and caps adaptive thinking budgets cleanly.
- **SVG & 3D Eval Tracking (`configs/beta_ide_profile.yaml`)** — logs tool-call retry drops and visual output pass metrics observed across beta test checkpoints.

```bash
python -m opus_beta_ide.cli --channel canary --thinking-budget 32768 --json
```

<p align="center">
  <img src="Screenshots/images3.png" alt="SVG code and rendered Pelican vector benchmark preview" width="48%" />
  <img src="Screenshots/images4.png" alt="Interactive 3D Seven Wonders showcase generated during beta testing" width="48%" />
</p>

## Live CLI Telemetry & Fallback Matrix

Structured runs keep API keys out of repository configs while allowing clean A/B comparisons between default production checkpoints and beta IDE agent loops.

<p align="center">
  <img src="Screenshots/images5.png" alt="Claude Code Beta IDE canary profiler terminal output" width="66%" />
</p>
