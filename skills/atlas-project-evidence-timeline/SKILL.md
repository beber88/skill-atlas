---
name: atlas-project-evidence-timeline
description: "Reconstruct a project's story without smoothing over uncertainty. Use when the user wants a project history or chronological report. Returns: A sourced narrative timeline."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Project Evidence Timeline

Reconstruct a project's story without smoothing over uncertainty.

## Choose this workflow

The user wants a project history or chronological report. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a future project schedule.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the source set, project boundary, and date basis.
2. Extract dated decisions, artifacts, reversals, and outcomes.
3. Link events by supported relationships while retaining gaps.
4. Write a timeline that distinguishes plans from actual completion.

## Delivery contract

Deliver: **A sourced narrative timeline.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent dates for undated material.
- Do not treat later recollection as contemporaneous evidence.
- Preserve superseded decisions as history.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
