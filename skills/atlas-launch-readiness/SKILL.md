---
name: atlas-launch-readiness
description: "Turn a launch date into a sequence of verifiable readiness decisions. Use when the user needs a product or campaign launch plan. Returns: A launch plan with readiness gates and fallback actions."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Launch Readiness

Turn a launch date into a sequence of verifiable readiness decisions.

## Choose this workflow

The user needs a product or campaign launch plan. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a software-only version release with no market launch.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define who can use the release and what must work at launch.
2. Map product, messaging, distribution, support, and measurement dependencies.
3. Build a dated plan with owners and go or no-go criteria.
4. Prepare launch-day checks and a first-week feedback review.

## Delivery contract

Deliver: **A launch plan with readiness gates and fallback actions.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not treat planned assets as completed.
- Use the user's actual timezone.
- Keep launch publication within explicit scope.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
