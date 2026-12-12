---
name: atlas-agent-cost-ledger
description: "Reconcile agent spending from actual usage and billing evidence. Use when the user wants an AI agent cost report or budget analysis. Returns: A cost ledger with source-backed totals and explicit gaps."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Agent Cost Ledger

Reconcile agent spending from actual usage and billing evidence.

## Choose this workflow

The user wants an AI agent cost report or budget analysis. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a forecast of business revenue unrelated to AI usage.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the period, providers, currencies, and available billing sources.
2. Normalize usage units and separate billed, estimated, and missing costs.
3. Reconcile credits, retries, subscriptions, and shared charges.
4. Summarize the main cost drivers with a reproducible calculation.

## Delivery contract

Deliver: **A cost ledger with source-backed totals and explicit gaps.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not turn unavailable costs into zero.
- Verify current provider rates when estimating.
- Do not read credentials or call paid classifiers merely to build the report.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
