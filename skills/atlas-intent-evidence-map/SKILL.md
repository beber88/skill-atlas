---
name: atlas-intent-evidence-map
description: "Recover the owner's actual goals from what they asked for. Use when the user requests a synthesis of goals across supplied conversations or notes. Returns: A sourced goal map and next-decision list."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: productivity
---

# Intent Evidence Map

Recover the owner's actual goals from what they asked for.

## Choose this workflow

The user requests a synthesis of goals across supplied conversations or notes. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a generic life-coaching exercise without source material.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the authorized source set and date range.
2. Extract explicit requests, corrections, constraints, and desired outcomes.
3. Separate current goals from superseded ideas and your own inference.
4. Produce an outcome map with evidence and unresolved tradeoffs.

## Delivery contract

Deliver: **A sourced goal map and next-decision list.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not infer personal traits from task requests.
- Do not store goals in memory unless asked.
- A historical request is not new action authorization.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
