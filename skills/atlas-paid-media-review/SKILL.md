---
name: atlas-paid-media-review
description: "Turn paid-media data into a prioritized campaign decision. Use when the user requests a paid advertising audit, plan, or optimization. Returns: A campaign review with proposed changes and measurement windows."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Paid Media Review

Turn paid-media data into a prioritized campaign decision.

## Choose this workflow

The user requests a paid advertising audit, plan, or optimization. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: writing a single ad headline without campaign analysis.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Align campaign scope, conversion action, dates, attribution, and currency.
2. Trace spend through delivery, clicks, qualified outcomes, and revenue.
3. Identify the main bottleneck and separate evidence from hypotheses.
4. Recommend bounded changes with guardrails and a readback plan.

## Delivery contract

Deliver: **A campaign review with proposed changes and measurement windows.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not infer causation from one metric.
- Verify current platform behavior.
- Execute changes only within the user's authorized campaign scope.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
