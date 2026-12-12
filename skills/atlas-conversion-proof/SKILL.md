---
name: atlas-conversion-proof
description: "Prove that a conversion event means what the business thinks it means. Use when the user needs conversion tracking implementation or debugging. Returns: An event specification and evidence of the tested path."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Conversion Proof

Prove that a conversion event means what the business thinks it means.

## Choose this workflow

The user needs conversion tracking implementation or debugging. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a channel budget allocation exercise.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the real-world action, event name, deduplication key, and consent state.
2. Trace the event from browser or server to the target reporting system.
3. Run a controlled test and inspect payloads and reporting lag.
4. Reconcile duplicates, missing events, and attribution definitions.

## Delivery contract

Deliver: **An event specification and evidence of the tested path.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not expose personal identifiers or tokens.
- Use synthetic test data when possible.
- A fired tag does not prove a reported attributable conversion.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
