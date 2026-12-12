---
name: atlas-domain-language-map
description: "Make the business concepts in a codebase explicit. Use when the user wants a domain model or clearer business vocabulary. Returns: A domain glossary and relationship map."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Domain Language Map

Make the business concepts in a codebase explicit.

## Choose this workflow

The user wants a domain model or clearer business vocabulary. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a visual styling or component-library task.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Gather terms from code, schemas, workflows, and supplied business context.
2. Define entities, value objects, events, and invariants.
3. Map ambiguous or overloaded terms to their owning modules.
4. Propose a glossary and testable domain rules.

## Delivery contract

Deliver: **A domain glossary and relationship map.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not treat database tables as the entire domain.
- Mark inferred business rules.
- Preserve distinctions that affect money or permissions.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
