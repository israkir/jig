---
name: audit-agent-setup
description: "Audits how a repository is set up for coding agents: AGENTS.md, provider files, skills, hooks, and the verify command. Use when the user asks to check, shorten, or improve agent instructions or agent setup."
license: GPL-2.0
metadata:
  version: "2.0.0"
  category: audit
---

# Audit the agent setup

The standard is `references/agent-setup-rules.md`. Read it first. The aim is less text that is all true, not more rules.

## Look

Read the root and nested `AGENTS.md`, `CLAUDE.md`, provider folders (`.claude`, `.cursor`, `.codex`, `.gemini`), `.agents/skills`, the hooks, and the CI workflow. Then test what they claim: run each documented command that is safe to run, follow each link, and run the verify command once. Compare project skill names with the user's own skills (`~/.claude/skills`, `~/.agents/skills`).

For each line of `AGENTS.md`, ask whether an agent would go wrong without it. If not, propose removing it.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Prefer deleting a duplicate over adding a file. Run the project's verify command and report what it printed. A rule the project decides not to follow becomes one line where it keeps exceptions, with the reason and a review date.
