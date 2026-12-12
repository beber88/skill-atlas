---
name: atlas-issue-root-causes
description: "Turn an issue backlog into a small set of fixable causes. Use when the user wants issue triage or backlog clustering. Returns: A root-cause backlog map and prioritized repair queue."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Issue Root Causes

Turn an issue backlog into a small set of fixable causes.

## Choose this workflow

The user wants issue triage or backlog clustering. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: implementing one already reproduced bug.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Read the authorized issues and record their current status.
2. Group reports by shared trigger, owning code, and likely cause.
3. Separate confirmed duplicates from related but distinct failures.
4. Recommend a repair order with representative reproduction cases.

## Delivery contract

Deliver: **A root-cause backlog map and prioritized repair queue.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not close issues without instruction.
- Do not infer shared cause from similar titles alone.
- Keep customer-specific details private.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
