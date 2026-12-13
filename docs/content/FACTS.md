# Facts register

Every factual claim the site makes, with its evidence. A claim with no evidence is deleted from the site, not softened. Evidence types:

- **Owner site**: the owner's own pages before any automated edit, commit `9161f21` (`en/pricing.html`, `tarifs.html`).
- **Owner brief**: a written instruction from the owner in a work brief (Rebrand, Monetization, Motion/Color/Rail, Godmode v2).
- **URL**: a page fetched and read, with the date read.
- **File**: a file in this repository that produces the number.

## Company and founder

| Claim | Evidence | Status |
|---|---|---|
| Echolith is a GEO, SEO and content studio | Owner brief (Rebrand, Godmode v2) | Kept |
| Based in Fès, Morocco, working with clients worldwide | Owner brief (Motion/Color/Rail: "founder Hamza Bentarhlia, Fès") | Kept |
| Founder: Hamza Bentarhlia | Owner brief; owner site | Kept |
| Founder background: customer retention and outbound sales on the North American market | Owner brief (Godmode v1, /about/ timeline: "retention and outbound sales on the North American market, the n8n/Odoo pipeline, KORTEX") | Kept |
| Founder built the production pipeline that runs the studio | Owner brief (same line) | Kept, without tool names (F09) |
| Founder background in business intelligence | None on file | Deleted |
| Studio previously traded as KORTEX | Owner site | Kept in history only, not in commercial copy |
| Languages served: English and French | Owner site (`knowsLanguage: fr, en`); Godmode v2 ("EN + FR only") | Kept |
| Email contact@echolith.studio | Owner brief (Rebrand) | Kept |
| Booking link cal.com/hamza-bentarhlia | Owner brief (Rebrand) | Kept, endpoint untouched |
| University of al-Qarawiyyin opened in 859; Fès has cited texts "for eleven centuries" | Fetch attempted 2026-12-12 on whc.unesco.org, guinnessworldrecords.com and en.wikipedia.org; none reachable from the build network | Deleted |

## Offer and prices

| Claim | Evidence | Status |
|---|---|---|
| Etch (FR Gravure), EUR 2,500 per month, 10 assets | Godmode v2 F10; owner site (GHOST at EUR 2,500, 2 articles plus 8 LinkedIn assets) | Kept |
| Carve (FR Taille), EUR 5,500 per month, 20 to 24 assets, recommended | Godmode v2 F10; owner site (SWARM at EUR 5,500, "Most popular") | Kept |
| Monolith (FR Monolithe), from EUR 12,000 per month, 28+ assets | Godmode v2 F10; owner site (TITAN from EUR 12,000) | Kept |
| Etch: 1 source per month, 2 long-form articles, 8 LinkedIn and social assets, voice and terminology guide, basic entity mapping, editorial review | Owner site | Kept |
| Carve: 4-article cluster per source (pillar, contrarian, comparison, FAQ), 12 to 16 social assets with a calendar, schema markup, internal linking, keyword clustering, newsletter restructuring, monthly strategy call | Owner site | Kept |
| Monolith: 2 or more sources per month, competitor comparison program (7+ competitors tracked), competitive messaging framework, dedicated channel and operator, weekly calls, citation tracking dashboard, CMS publishing automation, quarterly reviews, 24-hour response, white-label on request | Owner site | Kept, "custom n8n webhooks" rewritten as "CMS publishing automation" (F09) |
| Delivery: 5 business days on Etch and Carve, 3 to 4 on Monolith | Owner site (pricing FAQ) | Kept |
| Support: email with 48-hour response on Etch and Carve | Owner site | Kept |
| Revisions at no extra cost | Owner site | Kept |
| No setup fees, month to month, 30 days' notice, no penalty | Owner site | Kept |
| Upgrades immediate and prorated, downgrades at the next cycle | Owner site | Kept |
| Client owns 100% of the content from delivery | Owner site | Kept |
| Annual billing 20% below monthly | Owner site | Not shown; owner to confirm before it returns |
| No guarantee that any engine will cite the client | Owner site | Kept |
| Monthly citation check on every plan | Godmode v2 F08 refers to "the /pricing/ monthly check" | Kept; engines read from `data/engines.json` |
| Monthly check covers exactly 10 buyer questions | None on file | Number deleted; NEEDS_HUMAN |
| Prices in EUR; USD invoice on request; VAT or tax shown on the quote | Godmode v2 F13 draft | Kept, owner must confirm before merge |
| Not included: recording the source, publishing and community management, paid media | Owner site | Kept |

## Entry offers

| Claim | Evidence | Status |
|---|---|---|
| AI Citation Audit, EUR 490 | Owner brief (Monetization); `data/site.json` `auditPriceEur` | Kept |
| Audit covers 40 buyer questions, a written report and a 90-day plan | Owner brief (Monetization ladder) | Kept |
| Audit runs in "four engines" | Owner brief (Monetization) | Replaced by the list in `data/engines.json` (Godmode v2 F08); owner confirms the list |
| Audit fee credited in full against month one | Owner brief (Monetization; Godmode v2 Step 3) | Kept |
| Audit delivered in 5 business days | None on file beyond earlier automated copy | Kept as the plan turnaround is 5 business days; NEEDS_HUMAN to confirm for the audit |
| Free 30-minute strategy call: three of your buyers' questions tested live | Owner brief (Monetization: "Free strategy call: 3 of your buyers' questions tested live") | Kept |
| GEO Audit Checklist, free, behind the Pageclip form | Owner brief (Monetization; Godmode v2 Step 3) | Kept |
| Free gap analysis with a 15-page audit in 48 hours | Owner site, superseded by the paid audit in the Monetization brief | Deleted |

## Engines

| Claim | Evidence | Status |
|---|---|---|
| Engines checked: ChatGPT, Perplexity, Gemini, Claude, Google AI Overviews | `data/engines.json`, Godmode v2 F08 | Kept; owner confirms in NEEDS_HUMAN |
| Any per-tier reduction of that list | `data/engines.json` `byTier` (empty) | None declared |

## Proof and results

| Claim | Evidence | Status |
|---|---|---|
| Citation results for Echolith | `data/runs/` (no run file yet) | None shown. /proof/ states the method, the 40 questions and "Run 1 scheduled" |
| Client results, testimonials, logos, client counts | None on file | None shown |
| "Acme" examples | Fictional, built for illustration | Kept only with a visible "Sample data, fictional company" badge |
| "In our 2025 review of 300 supplier files, 41 percent..." | Fictional example sentence inside an article about writing specific claims | Kept only inside a labelled fictional example |

## Product facts shown as numbers

| Claim | Evidence | Status |
|---|---|---|
| 4 source types: blog post, YouTube video, podcast, webinar | Owner site ("video, podcast or webinar") plus blog posts in the Rebrand brief | Kept |
| 5 stages from source to citation | File: the method page lists the five stages | Kept |
| 2 languages | See above | Kept |
| 10 to 30+ assets per source | Derived from the tier asset counts (10, 20 to 24, 28+) | Kept as "10 to 28+" |

## Statistics in articles

Articles were checked for third-party statistics. None is kept without a fetched source. Each new statistic is added here with its URL and the date it was read.

| Statistic | Source URL | Read on | Status |
|---|---|---|---|
| No third-party percentage, market size or traffic figure | n/a | 2026-12-13 | None in any article |
| Audit question set: EN 3 to 14 words, median 9; FR 2 to 14, median 9.5; 1 branded; 8 name an engine | File: `data/questions.json` | 2026-12-13 | Kept in /blog/how-we-choose-audit-questions/ |
| Google ended the FAQ rich result on 7 May 2026 | https://developers.google.com/search/updates | 2026-12-13 | Kept |

## Sources checked for "Sources last verified"

Every external URL cited in an article was fetched on 2026-12-13. All returned HTTP 200. Articles carry `verified: 2026-12-13`.

| URL | HTTP | Read on |
|---|---|---|
| https://developers.google.com/search/docs/appearance/ai-features | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/appearance/structured-data/organization | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/appearance/structured-data/sd-policies | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/essentials/spam-policies | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/fundamentals/ai-optimization-guide | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/fundamentals/creating-helpful-content | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/specialty/international/localized-versions | 200 | 2026-12-13 |
| https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites | 200 | 2026-12-13 |
| https://developers.google.com/search/updates | 200 | 2026-12-13 |
| https://docs.perplexity.ai/guides/bots | 200 | 2026-12-13 |
| https://llmstxt.org | 200 | 2026-12-13 |
| https://schema.org/DefinedTerm | 200 | 2026-12-13 |
| https://schema.org/FAQPage | 200 | 2026-12-13 |
| https://schema.org/Organization | 200 | 2026-12-13 |
| https://schema.org/Person | 200 | 2026-12-13 |

