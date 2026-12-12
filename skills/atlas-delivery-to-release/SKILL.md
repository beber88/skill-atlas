---
name: atlas-delivery-to-release
description: "Carry a software change through a verified release boundary. Use when the user authorizes implementation and a release or deployment. Returns: A change and release receipt tied to a commit."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Delivery To Release

Carry a software change through a verified release boundary.

## Choose this workflow

The user authorizes implementation and a release or deployment. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a local-only code change without release scope.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the target environment and release acceptance criteria.
2. Implement and verify the requested behavior in the owned code.
3. Prepare version, migration, rollback, and release artifacts.
4. Publish within authorization and read back the actual deployed state.

## Delivery contract

Deliver: **A change and release receipt tied to a commit.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not publish private data.
- Do not equate a successful build with a live deployment.
- Stop when a required credential or approval is missing.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
