---
name: atlas-implementation-route
description: "Turn a software goal into ordered, verifiable work. Use when the user requests an implementation plan. Returns: An implementation plan ready for execution."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Implementation Route

Turn a software goal into ordered, verifiable work.

## Choose this workflow

The user requests an implementation plan. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: executing a plan already approved.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the current code, constraints, and observable target behavior.
2. Resolve architecture choices that materially affect the plan.
3. Break work into steps with owners, dependencies, and validation.
4. Identify migration, rollout, and unresolved decisions proportional to risk.

## Delivery contract

Deliver: **An implementation plan ready for execution.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent file locations.
- Avoid steps that merely restate the goal.
- Do not start external publication while planning.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
