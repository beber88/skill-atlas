---
name: atlas-change-impact-map
description: "Explain what a diff can break beyond the edited lines. Use when the user wants change-impact analysis or a diff walkthrough. Returns: A change-impact memo linked to the diff."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Change Impact Map

Explain what a diff can break beyond the edited lines.

## Choose this workflow

The user wants change-impact analysis or a diff walkthrough. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a complete review of an unchanged repository.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Fix the comparison base and inspect the actual changed files.
2. Trace callers, shared data, configuration, and public contracts.
3. Identify plausible regressions with concrete triggering conditions.
4. Recommend focused checks and separate findings from speculation.

## Delivery contract

Deliver: **A change-impact memo linked to the diff.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent affected paths.
- Do not treat style preference as a defect.
- Verify line references against the current diff.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
