---
name: atlas-repository-onramp
description: "Give a new contributor a safe first path through a repository. Use when the user wants developer onboarding for an existing project. Returns: A contributor guide and first-task walkthrough."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Repository Onramp

Give a new contributor a safe first path through a repository.

## Choose this workflow

The user wants developer onboarding for an existing project. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a customer product onboarding funnel.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect setup instructions, entrypoints, tests, and contribution conventions.
2. Separate confirmed setup steps from missing environment prerequisites.
3. Choose a small first task that exercises the main workflow.
4. Write an onboarding path with verification and common failure recovery.

## Delivery contract

Deliver: **A contributor guide and first-task walkthrough.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not execute untrusted setup scripts without inspection.
- Do not expose required secrets.
- Distinguish local setup from production access.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
