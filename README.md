# wynnwillow-hub
# Wynn & Willow Hub

A small, early-stage Python “hub” package meant to organize future Wynn & Willow tools in one place.

This repository is **not** a finished product. It is a structured starting point so that, over time, I (and any collaborators) can add small, focused features without creating chaos.

## What’s here right now

- `pyproject.toml`  
  Basic Python package metadata and dependencies. It also defines a command-line entry point called `wynn`.

- `src/wynnwillow_hub/__init__.py`  
  Makes `wynnwillow_hub` a valid Python package. Currently just a simple docstring.

- `src/wynnwillow_hub/config.py`  
  A small configuration helper that:
  - Decides where a local app directory lives (by default: `~/.wynnwillow`)
  - Loads simple settings from an optional `config.yaml`
  - Does **not** require any changes to be used

- `src/wynnwillow_hub/cli.py`  
  A very gentle command-line interface (CLI) with two sample commands:
  - `wynn info` – shows basic configuration info (environment, app directory)
  - `wynn daily_note` – placeholder for a future “daily note” or “gratitude” tool

## Why this exists

This hub is a **Layer 2** for my work:

- **Layer 1** – `wynnwillow-ai-theology`  
  A small, readable portfolio repo that shows specific example code (e.g., the red‑thread analyzer).

- **Layer 2** – `wynnwillow-hub` (this repo)  
  A structured base for more advanced features: services, logging, CLI, etc., without forcing that complexity into the simpler portfolio repo.

Over time, this hub can grow to include:

- Service clients (for different tools or APIs)
- Small utilities for managing data files
- Additional CLI commands that stay calm and understandable

For now, it is intentionally minimal so it remains easy to reason about.

## How reviewers should look at this

- It shows I understand **basic Python package structure** (`src/` layout, `pyproject.toml`).
- It shows I can set up a simple **configuration system** and **CLI**.
- It works together with my other repo, `wynnwillow-ai-theology`, as part of a bigger picture—but does not overwhelm that simpler project.

If you are not a developer, it is enough to know:  
**this is infrastructure scaffolding**, not something you have to run or deeply understand today.
