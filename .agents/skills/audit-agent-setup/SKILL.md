---
name: audit-agent-setup
description: "Audits how a repository is set up for coding agents: AGENTS.md, rules, skills, hooks, verify command, local start. Use when the user asks to check, shorten, create, or improve agent instructions."
license: GPL-2.0
metadata:
  version: "2.4.0"
  category: audit
---

# Audit the agent setup

The standard is `references/agent-setup-rules.md`, and `references/local-development.md` for how the project starts on a developer's machine. Read both first. When the user asks about one of them, audit that one only. The aim is less text that is all true, not more rules, and the same behaviour in every agent.

## Look

Read the root and nested `AGENTS.md`, `CLAUDE.md`, provider folders (`.claude`, `.cursor`, `.codex`, `.gemini`), `.agents/skills`, the hooks, and the CI workflow. Then test what they claim: run each documented command that is safe to run, follow each link, and run the verify command once. Start the project and sign in as an agent would, unless it is already running, and stop only what you started. Compare project skill names with the user's own skills (`~/.claude/skills`, `~/.agents/skills`).

For each line of `AGENTS.md`, ask whether an agent would go wrong without it. If not, propose removing it.

Then ask what each agent the team uses would do here. `references/agent-setup-rules.md` lists what each one reads and ignores. A rule that only one of them can see is a finding.

When there is no `AGENTS.md`, propose one: what the project is, the commands you ran and saw work, the verify command, the boundaries, and the section in `assets/working-agreement.md`. When there is one, propose that section only if it says nothing about how to work, and merge it with what is there.

## Report

| Rule | Status | Evidence | Proposed change |
|------|--------|----------|-----------------|

Try to disprove each fail before you report it, and drop what does not hold. Put the worst first. Status is pass, fail, unproven, or not applicable. Each fail gets its own row, with the file and line or the output that shows it. Passes share one closing line of rule ids. Say what you could not check.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows at their cause, in the project's own conventions, and nothing else. Prefer deleting a duplicate over adding a file. Run the project's verify command and report what it printed. When the project decides not to follow a rule and already keeps exceptions, add one line there with the reason and the issue that tracks it. Do not start a new file for it. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill.
