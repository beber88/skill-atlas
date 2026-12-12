---
name: atlas-vault-sync-check
description: "Diagnose a headless vault workflow without conflating local and synced state. Use when the user needs headless Obsidian sync setup, status, or troubleshooting. Returns: A sync diagnosis or verified configuration change."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Vault Sync Check

Diagnose a headless vault workflow without conflating local and synced state.

## Choose this workflow

The user needs headless Obsidian sync setup, status, or troubleshooting. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: an interactive desktop note-editing request.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the supported headless tool and authorized vault target.
2. Separate local files, remote sync status, credentials, and service state.
3. Identify the smallest corrective operation supported by current documentation.
4. Verify both local state and remote status when accessible.

## Delivery contract

Deliver: **A sync diagnosis or verified configuration change.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not expose tokens in output.
- Local file presence does not prove remote sync.
- Use existing account boundaries.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
