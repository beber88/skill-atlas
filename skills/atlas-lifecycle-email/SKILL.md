---
name: atlas-lifecycle-email
description: "Connect lifecycle messages to the next useful customer action. Use when the user wants onboarding, activation, renewal, or reactivation emails. Returns: A lifecycle sequence and trigger map."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Lifecycle Email

Connect lifecycle messages to the next useful customer action.

## Choose this workflow

The user wants onboarding, activation, renewal, or reactivation emails. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: cold outreach to people with no customer relationship.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the lifecycle state and triggering customer event.
2. Choose the one behavior each message should support.
3. Write the sequence with timing, suppression, and exit rules.
4. Measure customer outcomes and delivery health by cohort.

## Delivery contract

Deliver: **A lifecycle sequence and trigger map.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not send to suppressed recipients.
- Do not use opens as the sole success measure.
- Keep transactional and promotional purposes distinct.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
