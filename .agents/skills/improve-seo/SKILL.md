---
name: improve-seo
description: "Sets up and improves how search engines and AI answers find a site, and judges the last round. Use when the user asks about SEO, Google ranking or traffic, sitemaps, meta tags, or being cited by ChatGPT."
license: GPL-2.0
metadata:
  version: "1.0.0"
  category: build
---

# Improve search visibility

The result is that the right people find the right pages and do what the project needs. Every run judges the last one and then takes the next best step.

Read `references/seo-contract.md`, the standard, and `references/search-facts.md`, the facts that go out of date. The project's own rules win where they differ.

1. **Learn the purpose.** From the README, the product, and the pages, write three lines: who should find this, what they search for, and what they do next. Pick the matching row under "What matters for this project" in the standard. Ask only when the repository cannot tell you. If search is a poor way to reach these people, say so before you do anything else.
2. **Refresh the facts.** Read what is newer than the date in `references/search-facts.md`, starting with Google's change log. Open its other sources only when a finding depends on them. The search engine's own documentation beats that file, and both beat blogs and tool scores. Say what changed and matters here. With no web access, say how old the facts are.
3. **Judge the last run.** Ask first for the Search Console and Bing Webmaster Tools exports if you cannot reach them. Find the last run in the project's search notes, the backlog, and `git log`. For each change that shipped, compare the same pages over equal periods, before and after, with pages that were not touched. When untouched pages moved too, check the same dates last year and the ranking updates in that period before naming a cause. Say keep, revert, or too early. Then look for what the last run missed: open the pages that win the main searches now and name what they give a reader that ours do not.
4. **Measure.** Run this skill's `assets/seo_check.py` with Python 3 as `seo_check.py <url> --paths <file> --json <file>`, on a production build, and on the live site when there is one. The paths file is the project's own route list, because a page that nothing links to is found no other way. Keep the results outside the repository. Add `--compare <old file>` when an earlier result exists. A local server may treat trailing slashes and redirects unlike production, so confirm those there. Read a few pages of each template yourself, because the tool cannot judge content. Without search data, call demand and ranking unknown and do not estimate them.
5. **Choose.** Report each failure as rule, evidence, pages affected, and proposed change. Try to disprove each one first. Order them by what they block: pages that cannot be indexed, the wrong page indexed, a search need no page answers, a poor title or snippet, then extras. Take the few that matter. If nothing does, say that and stop.
6. **Change it.** Fix the template or the shared metadata code, not one page at a time. Leave out pages you propose to remove, so the fix does not promote them. Write only facts the project can support, and ask for the ones that are missing. Ask about a rating or claim already on the site that nothing supports. Add the guard in SEO20.
7. **Prove it.** Build, run the tool again with `--compare`, and read the HTML the server returns. Run the project's verify command.

When the user asked only for a check or an opinion, stop after step 5.

Ask before changing public URLs, removing or hiding pages from search, changing which crawlers may read the site, publishing, or submitting anything to a search engine. Each can lose traffic that takes months to return.

## Leave the next run something to judge

Record the date, the pages, what changed, the number it should move, and when to look again. Put it in the search notes or backlog the project keeps, otherwise in the reply. If there is no such place, offer once to keep `docs/seo.md`. Allow a few weeks before judging a ranking, and change one thing at a time on a page you want to learn from.

Report what was judged, what changed with the tool's before and after, what only the user can do, and what is unknown. Never promise a ranking or a date.
