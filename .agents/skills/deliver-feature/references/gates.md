# Feature delivery gates

This file is the standard for taking one request through to a verified change. A project cites it from `AGENTS.md`. The product, design, test, and review skills keep their own contracts. This file only says when to use them.

Read `jig.project.yaml` first. `constraints.security: high` is high-risk. A data migration is high-risk. A brief with no outcome measure is high-risk and is not ready to build.

| Id | Severity | Rule |
|----|----------|------|
| F1 | mandatory | Read `jig.project.yaml` and classify the request before any edit. Simple: a measured brief, no migration, and `constraints.security` is not `high`. High-risk: any one of those is missing or present as stated above. |
| F2 | mandatory | With no approved product brief, follow the product-manager skill and stop. Do not edit application code on this turn. |
| F3 | mandatory | A high-risk class, or an approved slice that still has two honest designs, follows the design-change skill and stops. Application code waits for an accepted decision. |
| F4 | mandatory | Build only the approved slice. The acceptance examples go to `write-tests` before the implementation. |
| F5 | mandatory | Follow `review-change` on the diff before calling the work finished. That skill edits nothing. |
| F6 | mandatory | Write `docs/jig-evidence/<slug>.yaml` with the skill, mode, rules, files, commands, and approval. `approval` stays `pending` until a person accepts the review. |

## Evidence

F1: `jig.project.yaml` and the class. F2: the brief and the stop. F3: `docs/decisions.md` when the class is high-risk. F4: the test that failed first. F5: the review findings. F6: the evidence file and the `jig evidence` output.
