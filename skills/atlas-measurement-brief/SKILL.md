---
name: atlas-measurement-brief
description: "Define metrics that connect behavior to a business decision. Use when the user needs analytics design, a KPI review, or a dashboard specification. Returns: A metric dictionary and measurement plan."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: growth
---

# Measurement Brief

Define metrics that connect behavior to a business decision.

## Choose this workflow

The user needs analytics design, a KPI review, or a dashboard specification. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: ad attribution modeling across multiple channels.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. State the decision each metric will support.
2. Define events, entities, denominators, and time windows.
3. Map collection, transformation, and reporting ownership.
4. Check sample records and explain missing or delayed data.

## Delivery contract

Deliver: **A metric dictionary and measurement plan.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not equate missing data with zero.
- Keep event counts separate from people.
- Show time zones and data freshness.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
