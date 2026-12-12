---
name: atlas-growth-feedback-loop
description: "Design a repeatable marketing loop with a useful stop condition. Use when the user wants a recurring growth process or feedback loop. Returns: A loop specification with state and review rules."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Growth Feedback Loop

Design a repeatable marketing loop with a useful stop condition.

## Choose this workflow

The user wants a recurring growth process or feedback loop. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a single campaign with no recurring cycle.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the output that becomes the next cycle's input.
2. Specify the signal, cadence, owner, and decision rule.
3. Add deduplication and a stop condition for missing or weak data.
4. Show one complete example cycle and its handoff.

## Delivery contract

Deliver: **A loop specification with state and review rules.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not create schedules without a scheduling request.
- Do not amplify vanity metrics.
- Keep the loop's actions within their authorization.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
