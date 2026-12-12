---
name: atlas-knowledge-workflow-design
description: "Design a retrieval workflow that can show where answers came from. Use when the user wants a knowledge assistant over authorized documents. Returns: A knowledge workflow design or prototype with evaluation cases."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Knowledge Workflow Design

Design a retrieval workflow that can show where answers came from.

## Choose this workflow

The user wants a knowledge assistant over authorized documents. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a one-off summary of one supplied document.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Define the questions, users, source boundaries, and freshness needs.
2. Choose ingestion, indexing, retrieval, and evidence presentation behavior.
3. Specify evaluation questions and unsupported-answer behavior.
4. Build or document the smallest workflow that can be tested.

## Delivery contract

Deliver: **A knowledge workflow design or prototype with evaluation cases.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not upload documents to a new model provider implicitly.
- Do not treat retrieval scores as truth.
- Keep account and document permissions in the answer path.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
