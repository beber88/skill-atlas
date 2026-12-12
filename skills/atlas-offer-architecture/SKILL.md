---
name: atlas-offer-architecture
description: "Build an offer whose value and limits are easy to understand. Use when the user wants to create or improve a commercial offer. Returns: An offer brief with a delivery and claims contract."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Offer Architecture

Build an offer whose value and limits are easy to understand.

## Choose this workflow

The user wants to create or improve a commercial offer. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: choosing a full product pricing model.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the buyer outcome and what the business can deliver.
2. Specify scope, proof, pricing structure, exclusions, and support.
3. Resolve the largest purchase risk with a supportable mechanism.
4. Write a concise offer page and delivery checklist.

## Delivery contract

Deliver: **An offer brief with a delivery and claims contract.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent guarantees the business cannot honor.
- Model fulfillment cost.
- Make material conditions visible.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
