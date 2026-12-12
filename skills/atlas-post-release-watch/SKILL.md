---
name: atlas-post-release-watch
description: "Verify a new release under real operating conditions. Use when the user asks to watch a release after deployment. Returns: A post-release verification receipt."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Post Release Watch

Verify a new release under real operating conditions.

## Choose this workflow

The user asks to watch a release after deployment. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: preparing a release that has not shipped.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the exact release, expected signals, and monitoring window.
2. Compare health and user-visible behavior against a pre-release baseline.
3. Investigate a meaningful deviation with logs and scoped reproduction.
4. Report stability or the required corrective action at the stopping point.

## Delivery contract

Deliver: **A post-release verification receipt.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not claim uptime for unobserved periods.
- Do not roll back without authorization.
- Keep monitoring within the requested duration.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
