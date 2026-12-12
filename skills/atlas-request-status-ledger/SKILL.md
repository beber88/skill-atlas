---
name: atlas-request-status-ledger
description: "Show progress against the user's outcomes rather than tool activity. Use when the user asks what is done across a request or project. Returns: A concise outcome-status report with receipts."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: productivity
---

# Request Status Ledger

Show progress against the user's outcomes rather than tool activity.

## Choose this workflow

The user asks what is done across a request or project. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a cost or token-usage report.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Recover the actual requested outcomes and accepted scope changes.
2. Link each outcome to artifacts, checks, and current blockers.
3. Classify completion using evidence rather than optimistic status text.
4. Report the next meaningful action and any decision the user must make.

## Delivery contract

Deliver: **A concise outcome-status report with receipts.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not label a draft as published.
- Do not infer inactivity from missing logs.
- Keep separate projects and source boundaries intact.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
