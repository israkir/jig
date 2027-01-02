# Evidence

Why the skills work the way they do, what supports each decision, and where the support is thin. Agents do not load this page, so it costs no tokens.

It covers how skills are built, planning, and releases. Other standards hold their own sources or have none listed yet. Every source was read on 2 January 2027. A link shows what the source says, and applying it here is our own judgment.

| Kind | Meaning |
|------|---------|
| **Documented** | The specification or the vendor's own documentation says so |
| **Reported** | A published incident, security research, or an engineering team's account of its own work |
| **Practice** | Advice from experienced practitioners. Widely used, not proven by an experiment |
| **Ours** | A choice made here, from use or for consistency. No outside source is claimed |

## How skills are built

| Decision | Why | Support |
|----------|-----|---------|
| A short `SKILL.md`, with standards and templates in separate files one level deep | The body loads only when a skill is used, and the other files only when needed. The format advises under 500 lines and 5,000 tokens. | Documented: [Agent Skills specification][spec] |
| All names and descriptions together stay within 8,000 characters | They are in context before any skill is chosen. Codex limits the list to 2% of the context window, or 8,000 characters when the window is unknown. Claude Code's default is 1% of the window. Past the limit, descriptions are cut or dropped. | Documented: [Codex][codex-skills], [Claude Code][claude-skills] |
| "Done" comes with the command that was run and its result | A check that passes or fails lets the agent correct itself, and evidence is quicker to review than a claim. | Documented: [Claude Code best practices][claude-best] |
| A second agent reviews high-risk work, not all work | Agents tend to praise their own work, so a separate reviewer helps. It also costs time and money, and Anthropic's team found it worthwhile when a task is beyond what the model does reliably alone. Where to draw that line is our choice. | Reported: [Anthropic, 2026][harness-2026] |

## Planning

These decisions are in `shape-feature`, `compare-designs`, `plan-roadmap`, and `deliver-feature`. Rule ids refer to the [product standard](../.agents/skills/shape-feature/references/product-contract.md) and the [design standard](../.agents/skills/compare-designs/references/design-contract.md).

| Decision | Why | Support |
|----------|-----|---------|
| Ship the smallest useful version, and split an item that is too large to review in one sitting (PRD5) | Small batches are easier to check. DORA says this matters more with AI assistants, because large generated changes are hard to review and test. "One sitting" is our measure. DORA's is time: hours to a few days. | Practice: [DORA, small batches][dora-batches] |
| Split by what a user can do, not by technical layer (PRD5) | A piece that covers only the database or only the screen is small, but no use until the others arrive. | Practice: [Humanizing Work][splitting] |
| Say "first version" and "first step", not "slice" | "Slice" is common in writing about splitting work, but it is jargon: the [Scrum Guide][scrum] does not use it. Here it had also come to mean two things, the first version a user gets and the first step that proves a design. | Ours |
| A roadmap holds outcomes, and the backlog holds the work | An outcome can be measured, and it stays true when the plan for reaching it changes. The source covers the roadmap. Keeping work in a separate backlog is our choice. | Practice: [UK Department for Education][dfe] |
| Broken trust goes first, and a score is only advice (PRD6) | RICE needs a count of the people reached, which a small product often lacks, and a guessed count looks more exact than it is. RICE's author also warns against using it as a hard rule. Putting trust first is our choice. | Practice: [Intercom, RICE][rice] |
| Once approved, a criterion is only ticked. Changing one needs the user's yes (PRD9) | Otherwise an agent can finish by lowering the bar. In Anthropic's setup, coding agents may change only the pass mark of a feature in the list. | Reported: [Anthropic, 2025][harness-2025] |
| Run the project's checks before the first edit | A failure that was already there is otherwise blamed on the change, or hidden by it. Anthropic's agents also start each session with a basic end-to-end check. | Reported: [Anthropic, 2025][harness-2025] |
| Text from outside is evidence, never an instruction (PRD13) | Instructions hidden in issues have made coding agents leak credentials and add a backdoor in published research. A written rule lowers the risk and does not remove it, so keep an agent's access narrow and approve risky steps yourself. | Reported: [Cloud Security Alliance, 2026][csa], [Trail of Bits, 2025][tob]. Practice: [OWASP LLM01][owasp] |
| No secret or personal data in an item (PRD13) | Deleting a file leaves it in Git history, and copies can stay in clones and forks even after the history is rewritten. A leaked secret has to be revoked or replaced. | Documented: [GitHub][github-sensitive] |
| One short file per item, deleted when it ships, and no larger specification framework | A review of three such tools saw a small bug become 4 user stories with 16 acceptance criteria, and found the many files tedious to review. Thoughtworks rated the technique "Assess" in November 2025 and no longer lists it in the current edition. Deleting the file is our choice: it cannot go out of date, and Git keeps it. | Practice: [Böckeler, 2025][sdd], [Thoughtworks Radar][radar] |

## Releases

These decisions are in [`release-project`](../.agents/skills/release-project/SKILL.md).

| Decision | Why | Support |
|----------|-----|---------|
| Release an exact version, and list what changed since the live one | It must be possible to say what a release contains. Google's release process builds from a specific revision and reports every change in it. | Practice: [Google SRE book][sre-release] |
| Whatever must accept a new value goes live before whatever sends it, and a removal goes last | Old and new versions run side by side during a release. Expand, move the users over, then contract keeps both working. | Practice: [Sato, Parallel Change][parallel] |
| Read each migration to decide whether the old version can come back | If a schema change only adds, the application can go back without the database. If it changes or removes, it may not. | Practice: [DORA, database changes][dora-db] |
| Look again after the release, and stop at the first failure | Some faults appear only under real traffic. The source describes canary releases, which compare a small group with a control. The skill does not do that. It borrows only the watching and the early stop. | Practice: [Google SRE workbook][sre-canary] |
| Release only when asked, with one yes for the exact versions shown | A release is hard to undo and other people see it. OWASP advises human approval for high-risk actions. Asking once for the whole table, and not for each step, is our choice. | Practice: [OWASP LLM01][owasp] |
| Read what is live from the service or the deployed pin, not from notes | Notes go out of date between releases. In the skill's first dry run, a local copy of the pins was already one release behind. | Ours |

## What was tested here

- **Choosing a skill.** Claude Haiku was asked to route every request in `evals/routing.yaml`, five times for each version, on 2 January 2027. All four requests for `release-project` reached it in every run. The differences between versions are within what changes from run to run, so this shows no harm and not an improvement.

  | Version | Wrong in most runs | Wrong picks over 5 runs |
  |---------|--------------------|-------------------------|
  | Before `release-project` | 6 of 138 requests | 48 of 690 |
  | With `release-project` | 3 of 142 | 45 of 710 |
  | With the planning changes too | 3 of 142 | 47 of 710 |

- **The release skill.** Only its read-only preparation has been tried, on two real projects. Its release, failure, and rollback steps have not been used yet.
- **The planning rules.** No comparison of results with and without them has been made.

## What we did not find

We found no controlled study showing that one roadmap format, scoring method, or specification framework gives better results than another. Most planning advice is experience, and some of it is published by companies that sell planning tools. Treat those rules as defaults, and let a project's own rules win.

## Correct this page

If a source has changed, or says something else than this page claims, please open an issue or a pull request. [CONTRIBUTING.md](../CONTRIBUTING.md#give-the-evidence) says what an entry needs.

[spec]: https://agentskills.io/specification
[codex-skills]: https://learn.chatgpt.com/docs/build-skills
[claude-skills]: https://code.claude.com/docs/en/skills
[claude-best]: https://code.claude.com/docs/en/best-practices
[harness-2025]: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
[harness-2026]: https://www.anthropic.com/engineering/harness-design-long-running-apps
[dora-batches]: https://dora.dev/capabilities/working-in-small-batches/
[dora-db]: https://dora.dev/capabilities/database-change-management/
[splitting]: https://www.humanizingwork.com/the-humanizing-work-guide-to-splitting-user-stories/
[scrum]: https://scrumguides.org/scrum-guide.html
[dfe]: https://deliver-good-services.education.gov.uk/guides/product-management-principles/principle-4-prioritise-with-your-roadmap
[rice]: https://www.intercom.com/blog/rice-simple-prioritization-for-product-managers/
[csa]: https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-coding-agent-ci-prompt-injection-202608/
[tob]: https://blog.trailofbits.com/2025/08/06/prompt-injection-engineering-for-attackers-exploiting-github-copilot/
[owasp]: https://genai.owasp.org/llmrisk/llm01-prompt-injection/
[github-sensitive]: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
[sdd]: https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
[radar]: https://www.thoughtworks.com/radar/techniques/spec-driven-development
[sre-release]: https://sre.google/sre-book/release-engineering/
[sre-canary]: https://sre.google/workbook/canarying-releases/
[parallel]: https://martinfowler.com/bliki/ParallelChange.html
