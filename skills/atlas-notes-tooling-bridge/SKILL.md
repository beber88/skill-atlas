---
name: atlas-notes-tooling-bridge
description: "Translate a note-taking task into the available tool's real commands. Use when the user asks to use Knap or a named note automation integration. Returns: A tool-specific operation plan or verified note change."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Notes Tooling Bridge

Translate a note-taking task into the available tool's real commands.

## Choose this workflow

The user asks to use Knap or a named note automation integration. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: general note-writing without a named integration.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the actual installed integration and inspect its advertised capabilities.
2. Map the note task to supported read and write operations.
3. Prepare the smallest command or connector call with explicit targets.
4. Verify the requested note result through readback.

## Delivery contract

Deliver: **A tool-specific operation plan or verified note change.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not invent CLI flags.
- Report a missing integration before promising execution.
- Do not install an integration merely because the skill was selected.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
