---
name: atlas-memory-capture-design
description: "Define what a memory system should retain and why. Use when the user wants a memory capture mode or retention configuration. Returns: A capture-mode specification with examples and exclusions."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Memory Capture Design

Define what a memory system should retain and why.

## Choose this workflow

The user wants a memory capture mode or retention configuration. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a writing tone or roleplay persona.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the future decisions the memory should support.
2. Specify event types, useful fields, exclusions, and retention boundaries.
3. Write synthetic examples of records to keep and records to omit.
4. Validate the configuration through the actual system's supported interface.

## Delivery contract

Deliver: **A capture-mode specification with examples and exclusions.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not enable observation or external notifications implicitly.
- Do not retain credentials or raw private payloads.
- Verify the actual configuration schema.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
