---
name: atlas-design-code-contract
description: "Turn an authorized design into an implementable UI contract. Use when the user wants to connect a Figma design to code or compare implementation. Returns: A design-to-code contract with verified references."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Design Code Contract

Turn an authorized design into an implementable UI contract.

## Choose this workflow

The user wants to connect a Figma design to code or compare implementation. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a generic UI critique with no design reference.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Retrieve the specified design through an available authorized tool.
2. Extract layout, states, assets, type roles, and responsive intent.
3. Map the design to existing components and missing behavior.
4. Produce an implementation brief or a grounded mismatch report.

## Delivery contract

Deliver: **A design-to-code contract with verified references.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent design access or node contents.
- Do not expose personal access tokens.
- Separate visible design from unspecified interactions.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
