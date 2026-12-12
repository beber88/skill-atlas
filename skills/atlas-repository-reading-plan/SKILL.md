---
name: atlas-repository-reading-plan
description: "Read an unfamiliar codebase in an order that reduces uncertainty. Use when the user wants a systematic repository learning pass. Returns: A repository learning brief with coverage boundaries."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Repository Reading Plan

Read an unfamiliar codebase in an order that reduces uncertainty.

## Choose this workflow

The user wants a systematic repository learning pass. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a narrow bug investigation with an identified owner.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inventory the repository's major surfaces without reading secrets or dependencies.
2. Choose entrypoints and representative paths that explain the system.
3. Read owning modules, contracts, and tests while recording questions.
4. Deliver an understanding map and a list of uninspected areas.

## Delivery contract

Deliver: **A repository learning brief with coverage boundaries.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not claim every file was read unless recorded.
- Do not load generated or vendor code indiscriminately.
- Use evidence to revise the reading order.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
