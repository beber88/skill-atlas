---
name: atlas-anthropic-integration
description: "Build a Claude integration from current official API contracts. Use when the user is implementing or debugging the Claude API or Anthropic SDK. Returns: An integration change with versioned documentation references."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Anthropic Integration

Build a Claude integration from current official API contracts.

## Choose this workflow

The user is implementing or debugging the Claude API or Anthropic SDK. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: using Codex settings or another provider's API.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the project's actual language, SDK version, and requested behavior.
2. Verify models, methods, parameters, and authentication in official sources.
3. Implement the smallest supported integration with error and usage handling.
4. Test with mocks first and use live paid calls only within authorization.

## Delivery contract

Deliver: **An integration change with versioned documentation references.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent model IDs or parameters.
- Do not read or expose credentials.
- Do not switch providers or incur paid usage merely because this skill was selected.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
