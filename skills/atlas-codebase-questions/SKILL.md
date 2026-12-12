---
name: atlas-codebase-questions
description: "Answer repository questions with a traceable chain of code evidence. Use when the user asks how an existing codebase behaves. Returns: A concise answer with code evidence and scope limits."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Codebase Questions

Answer repository questions with a traceable chain of code evidence.

## Choose this workflow

The user asks how an existing codebase behaves. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: designing an entirely new application.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Translate the question into the exact behavior or data path to inspect.
2. Find the owning entrypoint and follow its relevant calls.
3. Check conditions, errors, tests, and configuration that can change the answer.
4. Explain the behavior with precise file references and uncertainty.

## Delivery contract

Deliver: **A concise answer with code evidence and scope limits.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not answer from naming alone.
- Do not search unrelated workspaces.
- Separate expected behavior from observed execution.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
