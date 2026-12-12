---
name: atlas-word-workbench
description: "Create and edit Word documents with a verified rendered result. Use when the user needs a DOCX or DOTX document created, read, or edited. Returns: A usable Word file and a short verification note."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: documents
---

# Word Workbench

Create and edit Word documents with a verified rendered result.

## Choose this workflow

The user needs a DOCX or DOTX document created, read, or edited. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a plain-text draft with no Word file requirement.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the source file and requested edit boundaries.
2. Choose an available document tool that preserves needed structure.
3. Apply content and formatting while retaining unrelated sections.
4. Render or reopen the result and inspect pagination, tables, and headings.

## Delivery contract

Deliver: **A usable Word file and a short verification note.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not claim tracked changes were preserved without checking.
- Do not lose headers, footers, or document relationships.
- Keep supplied sources unchanged.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
