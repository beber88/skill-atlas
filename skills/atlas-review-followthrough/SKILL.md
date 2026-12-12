---
name: atlas-review-followthrough
description: "Follow an authorized review cycle until its real stopping condition. Use when the user asks to watch a PR or review cycle to readiness. Returns: A current review status with verified readiness evidence."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Review Followthrough

Follow an authorized review cycle until its real stopping condition.

## Choose this workflow

The user asks to watch a PR or review cycle to readiness. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a one-time code review with no monitoring request.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Record the exact PR, current head, checks, reviews, and requested stopping point.
2. Wait using bounded status checks and report only meaningful changes.
3. Address authorized failures with focused fixes and recheck the resulting head.
4. Stop at readiness, a required user action, or the user's requested limit.

## Delivery contract

Deliver: **A current review status with verified readiness evidence.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not merge unless authorized.
- Do not treat stale checks as current.
- Do not create a background automation just to track this task.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
