---
name: atlas-feature-delivery
description: "Deliver a scoped software change with evidence that it works. Use when the user asks to implement a feature or repair a bounded behavior. Returns: A reviewable change with validation evidence."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Feature Delivery

Deliver a scoped software change with evidence that it works.

## Choose this workflow

The user asks to implement a feature or repair a bounded behavior. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: writing a plan without implementation.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the owning code and define the observable acceptance criteria.
2. Choose the smallest design that satisfies the real constraints.
3. Implement the change while preserving unrelated work.
4. Run focused checks and report remaining runtime uncertainty.

## Delivery contract

Deliver: **A reviewable change with validation evidence.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not claim production behavior from local tests.
- Do not expand into unrelated refactors.
- Use the host's approval rules for external changes.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
