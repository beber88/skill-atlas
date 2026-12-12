---
name: atlas-past-work-retrieval
description: "Find the earlier decision without reading every past conversation. Use when the user asks about prior work or a previous decision. Returns: A sourced answer about past work."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Past Work Retrieval

Find the earlier decision without reading every past conversation.

## Choose this workflow

The user asks about prior work or a previous decision. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a question answerable from the current conversation alone.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the likely project, time range, and distinguishing terms.
2. Search an authorized memory index before fetching full records.
3. Read the smallest matching context needed to resolve the question.
4. Answer with dated provenance and any drift that needs current verification.

## Delivery contract

Deliver: **A sourced answer about past work.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not mix accounts or projects.
- Memory is historical context, not proof of current state.
- Do not write new memory unless requested.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
