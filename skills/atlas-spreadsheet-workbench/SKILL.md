---
name: atlas-spreadsheet-workbench
description: "Make spreadsheets whose formulas, data meaning, and layout can be checked. Use when the user needs spreadsheet creation, analysis, editing, or repair. Returns: A usable workbook with calculation checks and assumption notes."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: documents
---

# Spreadsheet Workbench

Make spreadsheets whose formulas, data meaning, and layout can be checked.

## Choose this workflow

The user needs spreadsheet creation, analysis, editing, or repair. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a database task with no spreadsheet input or output.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the workbook structure, source data, and financial or operational meanings.
2. Define inputs, formulas, units, dates, and missing-data behavior.
3. Implement the requested model or edits with source traceability.
4. Recalculate and check representative formulas, totals, error cells, and presentation.

## Delivery contract

Deliver: **A usable workbook with calculation checks and assumption notes.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not turn blanks into zero without a rule.
- Distinguish profit, inventory consumption, and cash movement.
- Do not call formula checks an accounting audit.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
