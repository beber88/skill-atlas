---
name: atlas-architecture-explorer
description: "Turn an architecture map into a useful exploration interface. Use when the user wants to view or build an interactive repository map. Returns: A usable map viewer or a clear viewer specification."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Architecture Explorer

Turn an architecture map into a useful exploration interface.

## Choose this workflow

The user wants to view or build an interactive repository map. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a business KPI dashboard.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Confirm the graph data, viewer tool, and desired exploration tasks.
2. Choose useful module, dependency, and execution-path views.
3. Build or open the authorized viewer using supported local tooling.
4. Check navigation, readable labels, and correct graph endpoints.

## Delivery contract

Deliver: **A usable map viewer or a clear viewer specification.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not expose a local viewer publicly by default.
- Do not print access tokens.
- Do not claim a running service from generated markup alone.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
