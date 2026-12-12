---
name: atlas-canvas-map
description: "Turn connected ideas into a valid editable canvas. Use when the user requests a JSON Canvas mind map or edits an existing canvas. Returns: An editable canvas file and a short navigation guide."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Canvas Map

Turn connected ideas into a valid editable canvas.

## Choose this workflow

The user requests a JSON Canvas mind map or edits an existing canvas. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a database view or ordinary prose summary.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inventory nodes, groups, links, and desired reading order.
2. Assign stable unique IDs and meaningful positions.
3. Write the requested canvas JSON with explicit edge endpoints.
4. Validate IDs, dimensions, endpoints, and overlap before delivery.

## Delivery contract

Deliver: **An editable canvas file and a short navigation guide.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Use the actual canvas schema.
- Do not invent a file target that was not supplied.
- Preserve IDs when editing.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
