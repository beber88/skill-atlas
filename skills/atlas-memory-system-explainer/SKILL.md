---
name: atlas-memory-system-explainer
description: "Explain a memory system from its actual data flow. Use when the user asks how a connected or local agent memory system works. Returns: A source-backed architecture explanation."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Memory System Explainer

Explain a memory system from its actual data flow.

## Choose this workflow

The user asks how a connected or local agent memory system works. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: searching for one past decision.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the specific product or implementation and its version.
2. Trace capture, storage, retrieval, injection, and deletion boundaries.
3. Separate confirmed local behavior from documentation and inference.
4. Explain what the user can inspect or control.

## Delivery contract

Deliver: **A source-backed architecture explanation.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not infer enabled capture from installed skills.
- Do not promise deletion or privacy behavior without evidence.
- Do not inspect unrelated conversation data.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
