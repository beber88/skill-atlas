---
name: atlas-skill-engineering
description: "Build a skill around a specific trigger and a testable outcome. Use when the user wants to create, revise, package, or evaluate an agent skill. Returns: A self-contained skill package with evaluation cases."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Skill Engineering

Build a skill around a specific trigger and a testable outcome.

## Choose this workflow

The user wants to create, revise, package, or evaluate an agent skill. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: executing a task using an already suitable skill.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the task, relevant trigger, nearby non-trigger, and required output.
2. Write concise instructions with domain-specific decisions and evidence checks.
3. Add only scripts or references that materially improve repeatability.
4. Test routing and representative behavior separately and label the actual coverage.

## Delivery contract

Deliver: **A self-contained skill package with evaluation cases.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not claim quality from a syntactic check alone.
- Do not broaden a skill to unrelated requests.
- Preserve upstream licenses for reused material.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
