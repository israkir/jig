# Search facts that go out of date

Checked against the sources below on 2026-12-23. Read what changed since then before relying on this file. When a source disagrees, the source is right: tell the user which line here is old.

## Where to look

| Source | Use it for |
|--------|------------|
| https://developers.google.com/search/updates | Every change to Google's search documentation, newest first. Start here |
| https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | What Google says does and does not help in AI Overviews and AI Mode |
| https://developers.google.com/search/docs/fundamentals/gen-ai-controls | How a site limits training, grounding, and AI answers at Google |
| https://developers.google.com/search/docs/essentials/spam-policies | What gets a site demoted or removed |
| https://developers.google.com/search/docs/appearance/structured-data/search-gallery | The structured data types that still do something |
| https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history | Dates of ranking updates, to compare with a drop in traffic |
| https://blogs.bing.com/webmaster | Changes at Bing, whose AI report also covers Copilot |
| https://developers.openai.com/api/docs/bots | OpenAI's crawlers |
| https://support.claude.com/en/articles/8896518 | Anthropic's crawlers |
| https://docs.perplexity.ai/docs/resources/perplexity-crawlers | Perplexity's crawlers |

## Crawlers

| Company | Finds pages for search answers | Fetches when a user asks | Training |
|---------|--------------------------------|--------------------------|----------|
| Google | `Googlebot`, for Search and its AI features | | `Google-Extended`, a `robots.txt` name only |
| Microsoft | `Bingbot` | | |
| OpenAI | `OAI-SearchBot` | `ChatGPT-User` | `GPTBot` |
| Anthropic | `Claude-SearchBot` | `Claude-User` | `ClaudeBot` |
| Perplexity | `PerplexityBot` | `Perplexity-User` | |

- Blocking a training crawler does not remove a site from that company's search. Blocking the search crawler does.
- `Google-Extended` also limits grounding in Gemini outside Search. It has no effect on Search ranking or on AI Overviews.
- To leave AI Overviews and AI Mode but stay in Search, use the generative AI setting in Search Console. `nosnippet`, `max-snippet`, and `data-nosnippet` work per page or passage, and also shorten the normal snippet.
- `ChatGPT-User` and `Perplexity-User` may ignore `robots.txt`, because a person asked for the page.
- A shared `robots.txt` signal against training is being adopted. Anthropic reads it since October 2026, and Google plans to in early 2027.

## AI answers

- Google's AI features use the normal Search index and ranking. A page must be indexed and allowed a snippet. "GEO" and "AEO" are, in Google's words, still SEO.
- Google ignores `llms.txt`. It neither helps nor harms there. Add one only for a named tool that reads it, such as a coding agent reading documentation.
- Google says there is no need to cut content into chunks, rewrite it for models, or add special markup. Pages made for each variant of a query fall under its scaled content policy.
- That policy now also covers attempts to manipulate AI answers.
- Search Console reports AI impressions by page, country, and device. Its Insights report shows query groups and impression share. Bing Webmaster Tools reports citations, the queries behind them, topics, and citation share.

## Retired or ignored

- FAQ rich results ended on 2026-05-07. How-to, practice problem, claim review, course info, estimated salary, learning video, special announcement, and vehicle listing results ended earlier. Harmless markup can stay. Do not add it for Google.
- Google ignores `priority` and `changefreq` in a sitemap, and a `lastmod` that proves inaccurate.
- `noindex` inside `robots.txt` does nothing.
- There is no preferred word count, and no score for authorship or trust that a tag can set.

## Recent rules that catch people

- Interfering with the back button is a spam violation since 2026, even when an ad script does it.
- Third-party content hosted for the host's reputation can bring a manual action. Its effect differs inside the European Economic Area since 2026-08-30.
- Review AI-written text, titles, descriptions, `alt` text, and markup for facts before publishing. Using AI is allowed. Publishing many pages without added value is not.

## Telling engines about changes

- Google: the sitemap, and URL Inspection for a few pages. Its Indexing API is only for job postings and livestreams.
- Bing and several others: IndexNow, for pages added, changed, or removed. Google does not use it.
