---
name: atlas-backup-restore-proof
description: "Make a backup useful by proving what it can restore. Use when the user wants a local backup setup or restore verification. Returns: A backup plan or tested restore receipt."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Backup Restore Proof

Make a backup useful by proving what it can restore.

## Choose this workflow

The user wants a local backup setup or restore verification. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a cloud synchronization configuration.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the authoritative data and supported backup mechanism.
2. Choose a consistent snapshot and record its version and scope.
3. Verify integrity and restore into an isolated location when permitted.
4. Document recovery steps and the data loss window.

## Delivery contract

Deliver: **A backup plan or tested restore receipt.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not overwrite live data during a test.
- Do not publish backup contents.
- A copied file is not proof of application-level recovery.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
