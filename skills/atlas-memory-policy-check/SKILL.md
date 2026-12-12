---
name: atlas-memory-policy-check
description: "Check a derived memory view against its declared boundaries. Use when the user requests alignment or consistency review of a memory cache. Returns: A memory consistency report and correction plan."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Memory Policy Check

Check a derived memory view against its declared boundaries.

## Choose this workflow

The user requests alignment or consistency review of a memory cache. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: general conversational memory search.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the authoritative records and the derived view being audited.
2. Write the inclusion and exclusion rules before inspecting differences.
3. Compare a bounded sample and record unsupported or missing entries.
4. Propose reversible corrections with a rebuild path.

## Delivery contract

Deliver: **A memory consistency report and correction plan.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not rewrite authoritative history.
- Do not infer permission to read other accounts.
- Do not persist private records in a public report.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
