---
name: atlas-browser-verification
description: "Verify a web app through real user actions and observable results. Use when the user requests browser testing, reproduction, or UI verification. Returns: A browser verification receipt with reproduction steps."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Browser Verification

Verify a web app through real user actions and observable results.

## Choose this workflow

The user requests browser testing, reproduction, or UI verification. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a code-only review with no browser behavior to verify.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Fix the target URL, environment, account boundary, and acceptance scenario.
2. Inspect the page and perform the relevant user actions.
3. Check visible results, network or console evidence when needed, and recovery states.
4. Report reproducible failures and the exact scope that passed.

## Delivery contract

Deliver: **A browser verification receipt with reproduction steps.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not submit external forms or purchases without authorization.
- Do not claim unseen viewports passed.
- Do not confuse a local build with production.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
