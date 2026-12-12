---
name: atlas-sync-boundary-check
description: "Set up synchronization without mixing accounts or data scopes. Use when the user wants cloud sync setup, diagnosis, or verification. Returns: A sync configuration or diagnosis with a readback receipt."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Sync Boundary Check

Set up synchronization without mixing accounts or data scopes.

## Choose this workflow

The user wants cloud sync setup, diagnosis, or verification. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a local filesystem backup with no cloud destination.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the source, destination, identity, and sync direction.
2. Inspect current permissions and conflict behavior.
3. Prepare or apply the requested configuration using supported tooling.
4. Verify a bounded test item and report propagation and deletion behavior.

## Delivery contract

Deliver: **A sync configuration or diagnosis with a readback receipt.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not enable cross-account sync implicitly.
- Do not upload private data to a new provider without scope.
- A connected account does not prove successful sync.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
