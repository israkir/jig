---
name: audit-legal
description: "Audits a project's legal position: licences to operate, financial advice, privacy, data and vendor terms, liability. Use when the user asks if a product is legal or compliant, or about GDPR, disclaimers, terms, or the right to use data."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: audit
---

# Audit the legal position

The result says what the project is in law, what it may do, where it is exposed, and what a lawyer still has to decide. It works for any project: an app, a paid API, an open-source library, an internal tool.

Read `references/legal-contract.md`, the standard, and `references/legal-sources.md`, how to find the law and the terms that apply. Package licences use DEP10 in `../audit-dependencies/references/dependency-contract.md`. Technical safety is `audit-security`. How a vendor client behaves is `audit-integration`.

This prepares the work of a lawyer and does not replace it. Never write that a project is "compliant" or "legal". Say what was checked, against which text, and how sure you are.

## Look

1. **Get the facts.** Read the project's own legal notes and backlog first, as leads: check each claim again in the code and in the governing text. From the code, the live pages, and the docs, write down who operates it and where, who uses it and where, who pays, and whether it is live. The repository often cannot say the operator, the countries, the paid plans, or which contracts are signed. Ask for those in one message with your best guess, and go on under stated assumptions.
2. **Follow what it does, not what it says.** For each feature, write what goes in, what comes out, and what the user is likely to do with it. Include generated text, alerts, scores, rankings, emails, and marketing pages. A disclaimer is a claim to test and not a fact.
3. **Pick the law.** Take only the countries of the operator and of the users, and only the activities found. Name each regime and the reason it applies. Say which ones you looked at and ruled out.
4. **Trace the data.** One table for personal data and one for each outside source. Build them from the schema, the network calls, and the client code, then compare them with the privacy notice and the vendor's terms.
5. **Read the text that governs.** Open the current statute, regulator page, or vendor terms, for the plan the project is on. Record the URL, the clause, and the date. Memory, a blog, and the vendor's marketing page are not enough for a fail. A PDF that does not open as text can be downloaded and extracted. When the text cannot be read, mark the row unproven and give the page to read. Opening the project's own site is fine. Keep its name and private details out of searches.

Read only. Do not accept terms, sign up, contact a vendor or a regulator, or print personal data or a secret.

## Report

Start with the **position**, in a few plain sentences: what the project is, the role it holds for each kind of data, which regulated activities it does, comes near, or stays clear of, and the limits that keep it there. Then the table:

| Rule | Status | Evidence | Governing text | Exposure | Proposed change |
|------|--------|----------|----------------|----------|-----------------|

Status is pass, fail, unproven, or not applicable. Evidence is the file and line, page, or output. Exposure is who could act, what they could do, and how likely that is given the facts. Order by exposure: what should stop now, what blocks launch, what can wait. The table is for the first two. What can wait is a short list with rule, evidence, and change. One problem gets one row, under the rule that fits best. Write the strongest argument for the project before you report a row, and drop it if that argument holds. Passes share one closing line of rule ids. The data tables from step 4 come after the findings, one line for each source or recipient.

Where a feature crosses a line, give the real choices with their cost: change the feature, limit who can use it, work under a licensed partner, get the licence or contract, or drop it. Recommend one.

End with two short lists: **questions for a lawyer**, each with the facts, the country, and the answer you expect, and **what could not be checked**. Say so plainly when something needs a lawyer before launch, such as a possible licence, health or children's data, a letter from a regulator, or a claim already made.

The report can be used against the project in a dispute. Give it in the reply, and do not commit it or put it in an issue unless the user asks.

Then stop and wait, unless the request already asked for fixes.

## After approval

Fix the approved rows and nothing else. Change what the product does before what the page says: a new sentence does not cure a feature that crosses a line. Notices and terms you write are drafts for a lawyer. They state only what the code does, and leave a visible gap for a fact you do not have, such as the company name, an address, or a retention period. Publishing them, blocking a country, deleting stored data, and signing anything each need a yes. Run the project's verify command and report what it printed. When rows are left and the project keeps a backlog, offer to log them with the plan-roadmap skill, worded as tasks and not as admissions.
