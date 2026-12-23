# Search standard

These rules cover pages meant to be found by people through a search engine or an AI answer. They do not cover a tool behind a login, beyond keeping it out of the index. Facts that go out of date, such as crawler names and supported markup, are in `search-facts.md`.

## What matters for this project

| Project | Put first | Usually a waste |
|---------|-----------|-----------------|
| Product or SaaS site | A page for each job the product does, pricing, honest comparisons, public docs | A blog of general advice |
| Documentation or open source | One page per task or error message, versions with one canonical, exact names in titles | Marketing pages in front of the answer |
| Shop | Product facts and stock in the HTML, category pages, control of filter URLs, product feed | Rewritten supplier text at scale |
| Local business | Business profile, one real page per real place and service, reviews from real customers | A page for every nearby town |
| Publisher or blog | First-hand reporting, named authors, internal links, updates to what already ranks | New dates on old text |
| Directory, marketplace, or data site | A page only where there is enough unique data, clear hubs, a rule for thin pages | Every filter combination indexed |
| App behind a login | The public pages, and the rest kept out of the index | Everything else |

## Rules

| Id | Severity | Rule |
|----|----------|------|
| SEO1 | mandatory | The site has a stated audience, language or country, and action it wants from a visitor. Each page meant for search answers one need of that audience, and no two pages compete for the same need. |
| SEO2 | mandatory | Every kind of route is indexable or not on purpose. Accounts, carts, internal search results, and previews are not. Private content and staging sit behind sign-in. A page kept out with `noindex` stays crawlable, because a crawler blocked by `robots.txt` never sees the tag. |
| SEO3 | mandatory | Status codes tell the truth. A missing page returns 404 or 410, not 200 and not a redirect to the home page. A moved page redirects permanently, in one step. Internal links point at the final URL. |
| SEO4 | mandatory | The main content, title, canonical, robots tag, and links are in the HTML the server returns. Google runs JavaScript, late and with limits, and many other crawlers do not. A page to be indexed never starts as `noindex` and relies on a script to remove it. |
| SEO5 | mandatory | One page has one absolute canonical URL, and the canonical, redirects, sitemap, internal links, and `hreflang` all agree on it. A canonical page names itself. Every page pointing at the home page is a defect. |
| SEO6 | recommended | A sitemap is generated from the same source as the routes and lists only canonical, indexable URLs that return 200 and that `robots.txt` allows. `lastmod` changes only when the content does. `robots.txt` names the sitemap. |
| SEO7 | mandatory | Links are `<a href>` with a real URL and words that describe the target. Every page meant for search is reachable by links from the home page, and the important ones in few steps. |
| SEO8 | recommended | Each page has its own title that says what is on it, in the words its audience uses, with the distinguishing part first. The `h1` agrees with it. Important pages have their own description. There is no ideal length to pad to and no keyword list. |
| SEO9 | mandatory | A page offers something its reader cannot get from the results that already exist: own data, tests, experience, a tool, a price, a real example. Claims are checked and sourced, and the author or owner is clear where trust matters. Reviews, ratings, numbers, credentials, experience, and dates are never invented. |
| SEO10 | mandatory | Nothing exists mainly to influence rankings or AI answers: mass-produced or near-identical pages, a page per keyword variant or per town with no real presence, hidden text, instructions aimed at a model, bought or exchanged links, planted mentions, rented sections, or a broken back button. Pages built from data are published only where each is useful alone. |
| SEO11 | conditional | Structured data uses a type the search engine supports today, parses, has its required properties, and says only what the page shows. It earns a richer result, not a higher one. |
| SEO12 | conditional | Each language or country version has its own URL. `hreflang` lists every version including itself, both ways, with absolute URLs and an `x-default`, and each version is its own canonical. Visitors are not forced to a version by their location. |
| SEO13 | conditional | A change of URLs, domain, or framework ships with a map from each old URL to its closest new one, tested before release. The redirects stay for at least a year. |
| SEO14 | mandatory | The owner has chosen which crawlers may read the site, separately for search engines, AI search, and model training. `robots.txt`, the CDN, and the firewall all carry out that choice. Check the last two, since they can block a crawler that `robots.txt` allows. |
| SEO15 | recommended | Images that carry meaning are `<img>` with a crawlable `src` and `alt` text that says what they show. Pages that are shared have `og:title`, `og:description`, and an absolute `og:image`. |
| SEO16 | recommended | Pages meant for search meet the project's performance budgets and work on a phone: `../../audit-frontend/references/web-contract.md`. A good score does not make up for weak content, so stop at the budget. |
| SEO17 | recommended | The site is verified in Google Search Console and Bing Webmaster Tools. Success is the action in SEO1, then clicks from people who did not search for the brand. Position, impressions, and tool scores only explain those. AI visibility is read from the engines' own reports, not from asking a chatbot once. |
| SEO18 | conditional | A shop's feed and a business's profile match the site on price, stock, hours, name, and address. |
| SEO19 | advisory | An agent acting for a person can use the main flow: real buttons and links, labelled fields, prices and terms in text. The accessibility rules in the web standard already ask for this. |
| SEO20 | recommended | A check in the project's own test run fails when a template loses its title or canonical, when a public page becomes `noindex`, or when a private one stops being so. |

## Evidence

SEO1: the stated purpose, and a list of page against need. SEO2: the route list with its indexing choice, and the response for one page of each kind. SEO3: the status of a made-up URL and of one old URL. SEO4: the HTML from a plain request, compared with the rendered page. SEO5 to SEO7: the tool's output and the code that builds canonicals and the sitemap. SEO8: titles from every template. SEO9: what the page has that the current top results lack, with their URLs, and the source of each claim. SEO10: a sample of generated pages read side by side. SEO11: a validator result, or the documentation page that lists the required properties. SEO12: both directions of one language pair. SEO13: the map and a run over it. SEO14: `robots.txt`, the CDN's bot settings, and server logs of real crawler requests. SEO15: the markup of one page per template. SEO16: the measured budgets. SEO17: the exported report with its dates. SEO18: one item compared across both. SEO19: the accessibility tree of the main flow. SEO20: the test, seen failing once.

A page fetched with a crawler's user agent proves little about a firewall, which may check the address too. Logs do.
