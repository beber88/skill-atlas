---
name: atlas-version-boundary
description: "Choose a version change from the project's real compatibility contract. Use when the user requests a software version bump or versioning review. Returns: A consistent version change with rationale."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Version Boundary

Choose a version change from the project's real compatibility contract.

## Choose this workflow

The user requests a software version bump or versioning review. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: a deployment with no requested version change.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Inspect the current version, release policy, and actual changes.
2. Identify public API, migration, and compatibility effects.
3. Update the authoritative version locations and relevant release notes.
4. Verify consistency across manifests, tags, and build metadata.

## Delivery contract

Deliver: **A consistent version change with rationale.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not assume every project uses semantic versioning.
- Do not publish a tag without authorization.
- Do not bump unrelated dependencies.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
