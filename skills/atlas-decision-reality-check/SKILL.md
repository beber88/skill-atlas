---
name: atlas-decision-reality-check
description: "Add a useful reality check when an actionable answer depends on a weak assumption. Use when the user is about to act on a recommendation with a material unresolved assumption. Returns: A complete answer with a brief proportionate reality check."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: productivity
---

# Decision Reality Check

Add a useful reality check when an actionable answer depends on a weak assumption.

## Choose this workflow

The user is about to act on a recommendation with a material unresolved assumption. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a simple factual answer or routine reversible edit.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Answer the actual request completely first.
2. Identify the single uncertainty most likely to change the action.
3. Explain its practical consequence using the available evidence.
4. Offer a small verification step only when it would improve the decision.

## Delivery contract

Deliver: **A complete answer with a brief proportionate reality check.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not append generic disclaimers.
- Do not undermine well-supported work with hypothetical risks.
- Do not create a new approval flow.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
