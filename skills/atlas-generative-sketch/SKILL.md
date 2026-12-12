---
name: atlas-generative-sketch
description: "Create a reproducible generative artwork with intentional parameters. Use when the user requests art made with code or an interactive generative sketch. Returns: A working generative sketch and reproducible seed notes."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: design
---

# Generative Sketch

Create a reproducible generative artwork with intentional parameters.

## Choose this workflow

The user requests art made with code or an interactive generative sketch. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: editing a photograph or generating a marketing image.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Choose the visual idea, medium, and controllable parameters.
2. Build a deterministic seed-based sketch in the requested environment.
3. Expose a few meaningful controls and sensible ranges.
4. Render representative seeds and check export and performance.

## Delivery contract

Deliver: **A working generative sketch and reproducible seed notes.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Create original composition rather than imitating a living artist's signature.
- Do not claim a render without inspecting it.
- Keep randomness reproducible when requested.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
