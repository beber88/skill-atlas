---
name: atlas-interactive-workbench
description: "Build an interactive artifact that works beyond its first screen. Use when the user wants a browser-based tool, dashboard, or multi-state artifact. Returns: A working browser artifact with verification notes."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Interactive Workbench

Build an interactive artifact that works beyond its first screen.

## Choose this workflow

The user wants a browser-based tool, dashboard, or multi-state artifact. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a static illustration or prose-only explanation.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the user's job, input data, output, and state transitions.
2. Choose the smallest runtime and component structure that fits the task.
3. Implement realistic data handling, interactions, and recovery states.
4. Test the main path and export or sharing behavior in the target environment.

## Delivery contract

Deliver: **A working browser artifact with verification notes.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Keep demonstration data labeled.
- Do not claim persistence or synchronization without implementing it.
- Do not expose private data in shareable builds.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
