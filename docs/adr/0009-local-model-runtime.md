# 0009. Detect a user-installed Ollama first; bundle later

- Status: Accepted
- Date: 2026-12-04
- Implemented: Not yet

## Context
Forge Lab promises a working local model. A runtime can be (A) installed by the user, (B) detected with guided setup, or (C) bundled with the app together with a default model. Bundling raises model licensing, download size (gigabytes), update channels, hardware detection (CPU, GPU, memory) and first-run experience.

## Decision
The first releases use **A**: the user installs Ollama; Forge Lab connects to `http://127.0.0.1:11434` by default (configurable), reports readiness, lists installed models, and explains how to install or pull one when none is available. **B** (detection and in-app guidance, pulling a recommended small model with consent and progress) follows. **C** is evaluated with the desktop distribution.

## Consequences
- No runtime or model weights to license, ship or update.
- One extra setup step for the user, softened by clear readiness and empty states.
- The provider seam (ADR 0008) means a bundled runtime later is another adapter or another default URL, not a redesign.

## Alternatives considered
**Bundle from day one:** maximal convenience; it takes on packaging and licensing work before the product has proved itself.

## Revisit when
Desktop packaging starts, or setup friction shows up as the main reason people stop at first launch.
