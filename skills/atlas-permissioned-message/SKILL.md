---
name: atlas-permissioned-message
description: "Write a useful SMS sequence with clear timing and consent boundaries. Use when the user requests business SMS copy or a messaging flow. Returns: An SMS draft and send-rule specification."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Permissioned Message

Write a useful SMS sequence with clear timing and consent boundaries.

## Choose this workflow

The user requests business SMS copy or a messaging flow. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a long-form email newsletter.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the recipient relationship, purpose, locale, and permission state.
2. Choose a short message with one clear action.
3. Specify timing, frequency, suppression, and opt-out handling.
4. Check current local requirements and measure real responses.

## Delivery contract

Deliver: **An SMS draft and send-rule specification.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not send messages without instruction.
- Verify current carrier and legal constraints.
- Avoid sensitive personal information in message bodies.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
