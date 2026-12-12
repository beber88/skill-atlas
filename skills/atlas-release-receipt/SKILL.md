---
name: atlas-release-receipt
description: "Ship a release with a clear version, rollback path, and readback. Use when the user authorizes a software release or publication. Returns: A release receipt and recovery notes."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Release Receipt

Ship a release with a clear version, rollback path, and readback.

## Choose this workflow

The user authorizes a software release or publication. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: implementing a feature before it is release-ready.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Confirm the release target, current head, required checks, and version policy.
2. Prepare the changelog and any migration or compatibility notes.
3. Publish through the supported release path within authorization.
4. Read back the released artifact and link it to the commit.

## Delivery contract

Deliver: **A release receipt and recovery notes.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not release uncommitted private files.
- Do not equate a tag with successful deployment.
- Do not bypass failing required checks.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
