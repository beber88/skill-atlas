---
name: atlas-project-ledger
description: "Make long work resumable through a small evidence ledger. Use when the user needs a persistent plan for a multi-step project. Returns: Task, findings, and progress files with clear status."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: productivity
---

# Project Ledger

Make long work resumable through a small evidence ledger.

## Choose this workflow

The user needs a persistent plan for a multi-step project. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a simple answer with no multi-step work.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Write the goal, owned scope, acceptance criteria, and current state.
2. Separate task sequence, discovered evidence, and progress receipts.
3. Update after a decision, completed step, or meaningful blocker.
4. Leave the next executable action and required context for resumption.

## Delivery contract

Deliver: **Task, findings, and progress files with clear status.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not write to global memory without instruction.
- Do not mark unverified work complete.
- Do not turn routine tool calls into noisy diary entries.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
