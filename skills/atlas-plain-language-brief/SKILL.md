---
name: atlas-plain-language-brief
description: "Explain a confusing artifact in plain language without losing the important parts. Use when the user asks what a document, change, system, or error actually means. Returns: A plain-language explanation grounded in the artifact."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: productivity
---

# Plain Language Brief

Explain a confusing artifact in plain language without losing the important parts.

## Choose this workflow

The user asks what a document, change, system, or error actually means. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a request to implement a change without explanation.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the exact artifact and the reader's decision.
2. Explain its purpose and the few mechanisms that matter.
3. Use one concrete example and define necessary terms.
4. State the practical implications and what remains uncertain.

## Delivery contract

Deliver: **A plain-language explanation grounded in the artifact.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not oversimplify material conditions.
- Do not invent missing context.
- Do not replace the user's question with a broader lecture.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
