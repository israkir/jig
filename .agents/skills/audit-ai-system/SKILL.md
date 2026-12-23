---
name: audit-ai-system
description: "Audits an application that calls a model: tools, loop bounds, model fallback, evaluation set, traces, and token cost. Use when the user asks to check an LLM feature, an agent loop, retrieval, or model spend. To design one, use compare-designs."
license: GPL-2.0
metadata:
  version: "2.3.0"
  category: audit
---

# Audit an AI system

The standard is `references/ai-system-contract.md`. Read it first. When the code calls no model, say so and stop.

## Look

Find every model call, the prompts, the tool definitions, the loop, the evaluation set, and the traces. Follow one real request from the user's input to the side effect. Run the evaluation command if there is one, and say what it costs before a run that is not cheap.

Check provider-specific claims, such as model ids, limits, and caching behaviour, against that provider's current docs and not from memory.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Re-run the evaluation set after a change to the model, prompt, tools, or retrieval. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
