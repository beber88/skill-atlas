---
name: atlas-source-to-deck
description: "Turn a source document into a clear, reviewable presentation story. Use when the user wants a presentation based on supplied material. Returns: A presentation outline or verified deck file."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: documents
---

# Source To Deck

Turn a source document into a clear, reviewable presentation story.

## Choose this workflow

The user wants a presentation based on supplied material. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a deck assembled from an empty creative brief.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify audience, meeting purpose, and the decision the deck supports.
2. Extract the source's central claims, evidence, and caveats.
3. Build a slide narrative with one job per slide.
4. Create the deck through available tooling and inspect its rendered output.

## Delivery contract

Deliver: **A presentation outline or verified deck file.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not turn uncertainty into a confident headline.
- Do not fabricate figures or sources.
- An outline is not an exported deck.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
