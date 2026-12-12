---
name: atlas-vault-command-runner
description: "Make precise Obsidian CLI changes with verified targets. Use when the user requests a vault operation through the Obsidian CLI. Returns: A verified vault command result with exact targets."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Vault Command Runner

Make precise Obsidian CLI changes with verified targets.

## Choose this workflow

The user requests a vault operation through the Obsidian CLI. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a headless sync service or a pure Markdown draft.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Check the local command help and target vault.
2. Resolve the exact note paths and intended changes.
3. Execute only the requested operation and capture its result.
4. Read back the changed note or list result.

## Delivery contract

Deliver: **A verified vault command result with exact targets.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not guess commands from memory.
- Do not open unrelated vaults.
- Do not enable bulk overwrites implicitly.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
