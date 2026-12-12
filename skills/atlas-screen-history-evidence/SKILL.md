---
name: atlas-screen-history-evidence
description: "Answer a screen-history question from a bounded authorized time window. Use when the user explicitly asks to search recorded screen or audio history. Returns: A bounded history answer with timestamps."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: knowledge
---

# Screen History Evidence

Answer a screen-history question from a bounded authorized time window.

## Choose this workflow

The user explicitly asks to search recorded screen or audio history. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a request to control the current browser.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Confirm the relevant time range, application, and question.
2. Use the available authorized history tool to find matching records.
3. Read only the context needed and distinguish OCR from visible content.
4. Answer with timestamped evidence and uncertainty.

## Delivery contract

Deliver: **A bounded history answer with timestamps.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not monitor unrelated activity.
- Do not expose credentials or other people's private information.
- Do not claim a recording exists without a tool result.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
