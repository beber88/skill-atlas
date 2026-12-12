---
name: atlas-experiment-decision
description: "Design an experiment that can change a decision. Use when the user needs an A/B test hypothesis, measurement plan, or result review. Returns: An experiment brief or evidence-limited decision memo."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Experiment Decision

Design an experiment that can change a decision.

## Choose this workflow

The user needs an A/B test hypothesis, measurement plan, or result review. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a general marketing brainstorm without an experiment.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Name the decision and define the primary metric.
2. Specify variants, assignment unit, population, and guardrails.
3. Choose the stopping rule using available traffic and uncertainty.
4. Report the result with denominators and an action tied to the decision.

## Delivery contract

Deliver: **An experiment brief or evidence-limited decision memo.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not call a noisy result a win.
- Separate exploratory segments from planned analysis.
- Check sample-ratio mismatch and time effects.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
