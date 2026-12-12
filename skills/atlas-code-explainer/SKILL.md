---
name: atlas-code-explainer
description: "Explain a difficult code path at the reader's level. Use when the user wants a function, algorithm, or execution path explained. Returns: A grounded explanation with a worked example."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Code Explainer

Explain a difficult code path at the reader's level.

## Choose this workflow

The user wants a function, algorithm, or execution path explained. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: changing behavior without a request for explanation.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the reader's goal and the exact code under discussion.
2. Trace inputs, transformations, state changes, and outputs.
3. Use a small concrete example and an edge case.
4. Connect the explanation back to the actual lines and limitations.

## Delivery contract

Deliver: **A grounded explanation with a worked example.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent runtime values.
- Explain side effects and error paths.
- Keep analogies subordinate to the code.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
