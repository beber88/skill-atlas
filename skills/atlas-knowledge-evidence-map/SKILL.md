---
name: atlas-knowledge-evidence-map
description: "Connect documents into a source-backed knowledge map. Use when the user wants a knowledge graph or synthesis across supplied documents. Returns: A knowledge map with claim-level provenance."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Knowledge Evidence Map

Connect documents into a source-backed knowledge map.

## Choose this workflow

The user wants a knowledge graph or synthesis across supplied documents. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a code dependency graph without document claims.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the question and the authorized source set.
2. Extract entities and claims with source locations.
3. Connect relationships while preserving contradictions and dates.
4. Deliver a browsable map or structured graph with evidence links.

## Delivery contract

Deliver: **A knowledge map with claim-level provenance.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not merge similar names without evidence.
- Do not present a model inference as a quoted fact.
- Do not silently discard conflicting sources.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
