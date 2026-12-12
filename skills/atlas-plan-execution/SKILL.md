---
name: atlas-plan-execution
description: "Execute an existing plan while keeping status tied to evidence. Use when the user supplies an implementation plan and asks to carry it out. Returns: An executed plan with completion receipts and remaining work."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Plan Execution

Execute an existing plan while keeping status tied to evidence.

## Choose this workflow

The user supplies an implementation plan and asks to carry it out. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: designing a plan from an ambiguous goal.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Check the plan against the current code and task authorization.
2. Identify dependencies and the next runnable step.
3. Implement each owned step and record its actual validation.
4. Update the plan when evidence changes the required work.

## Delivery contract

Deliver: **An executed plan with completion receipts and remaining work.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not follow stale steps blindly.
- Do not spawn agents unless authorized.
- Do not mark a step done because code was merely written.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
