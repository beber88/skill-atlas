---
name: atlas-prompt-contract
description: "Turn a vague AI request into a testable task brief. Use when the user wants to write, repair, or evaluate a prompt for a stated tool. Returns: A ready-to-use prompt with inputs and acceptance criteria."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: productivity
---

# Prompt Contract

Turn a vague AI request into a testable task brief.

## Choose this workflow

The user wants to write, repair, or evaluate a prompt for a stated tool. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a request to execute the task itself rather than write a prompt.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the target tool and the job it must finish.
2. Separate instructions, supplied data, constraints, and examples.
3. Write an output contract and a failure example.
4. Deliver a copyable prompt plus two ways to test it.

## Delivery contract

Deliver: **A ready-to-use prompt with inputs and acceptance criteria.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not request hidden chain of thought.
- Do not claim prompt compatibility without testing.
- Leave missing inputs as explicit placeholders.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
