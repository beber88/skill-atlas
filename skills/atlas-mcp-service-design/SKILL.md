---
name: atlas-mcp-service-design
description: "Expose an integration through a small, well-defined MCP tool surface. Use when the user wants an MCP server or a tool integration designed or built. Returns: An MCP server or implementation specification with contract tests."
license: MIT
metadata:
  author: beber88
  version: "0.1.0-alpha.2"
  category: engineering
---

# Mcp Service Design

Expose an integration through a small, well-defined MCP tool surface.

## Choose this workflow

The user wants an MCP server or a tool integration designed or built. Interpret the user's intended outcome in their own language; an exact skill name is unnecessary. Read relevant conversation context before asking for inputs that may already be available.

A nearby request this skill does **not** own: calling an existing connector for a one-off task.

## Establish the job

Identify the target artifact or system, the intended reader or user, and the observable result. Ask for missing information only when it changes the work materially. Use explicit assumptions for low-risk gaps and leave consequential unknowns visible.

## Work through the domain

1. Identify the actual user workflows and external API constraints.
2. Design narrow tools with explicit schemas, errors, and permission boundaries.
3. Implement against the current official MCP SDK and provider API.
4. Test normal, denied, malformed, and paginated paths.

## Delivery contract

Deliver: **An MCP server or implementation specification with contract tests.** Use the user's requested language and format. Include evidence for material conclusions, distinguish inspected or executed results from proposed work, and identify the next action only when work remains.

## Check before calling it done

- Do not expose secrets in tool output.
- Do not create overly broad execution tools by default.
- Verify protocol and SDK versions.
- Compare the delivered result to the actual request and report material gaps.

## Tool boundary

Use tools advertised by the current host. When a required connector, runtime, renderer, or account is unavailable, explain what can be produced now and what remains unverified. Skill selection adds workflow guidance; it does not grant permission to publish, send, deploy, install software, or read unrelated sources. Respect the user's existing authorization and the host's permission rules.
