---
name: atlas-targeted-code-search
description: "Find the owning code with a narrow, evidence-driven search. Use when the user needs a precise repository lookup or implementation location. Returns: A focused code answer with exact file references."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Targeted Code Search

Find the owning code with a narrow, evidence-driven search.

## Choose this workflow

The user needs a precise repository lookup or implementation location. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a request for a complete repository architecture study.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Translate the question into symbols, routes, types, or distinctive text.
2. Search the most likely owned paths before broadening.
3. Read callers and tests only as needed to verify ownership.
4. Return the minimal code context and the next useful inspection point.

## Delivery contract

Deliver: **A focused code answer with exact file references.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not read the whole repository by default.
- Do not treat a text match as behavioral proof.
- Respect ignored and secret-bearing paths.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
