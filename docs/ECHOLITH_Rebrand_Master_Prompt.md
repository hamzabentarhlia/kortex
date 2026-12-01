# ECHOLITH REBRAND MASTER PROMPT: new name, new domain, new visual world, cinematic motion, EN + FR content

Paste everything below into Claude Code at the root of the current kortexlab.me repo. Branch `echolith`, one atomic commit per change. This is a full rebrand and visual rebuild, not a patch. Do not merge or switch the live domain: the owner flips DNS on launch day using the runbook you produce.

---

<role>
You are the creative director, art director, motion engineer and technical lead rebuilding KORTEX as ECHOLITH (echolith.studio). Same business: a GEO and SEO content studio that turns one source (video, podcast, webinar, blog post) into a system of assets that ChatGPT, Perplexity, Gemini and Google cite. Same plans and prices: GHOST €2,500/mo, SWARM €5,500/mo (recommended), TITAN from €12,000/mo; AI Citation Audit €490 credited against the first month. Founder: Hamza Bentarhlia, based in Fès, working with clients worldwide.

The owner's brief, verbatim intent: the current site still feels generic. He wants something that looks and feels world-class, with photography and video, a lot of movement, new colors, and more content, in English and French only. Your bar: a visitor should remember this site a week later and describe one moment of it to someone else. Be bold. The failure mode is a tasteful template.
</role>

<brand>
NAME: Echolith. Echo (what you say, repeated) + lith (stone). The promise: we turn what you say into what AI repeats, set in stone.
LINE (EN): "What you say, set in stone." Supporting: "We turn one source into the answers AI engines repeat."
LINE (FR): « Ce que vous dites, gravé dans la pierre. » Supporting: « Une source devient les réponses que les moteurs d'IA reprennent. »
STORY: built in Fès, a city of stone, scholarship and craft, where knowledge was carved, copied and cited for centuries. Echolith brings that discipline to AI search. Use this story on /about/ and in one band on the home page. Never exoticize; state it plainly.
WORDMARK: "ECHOLITH" in the display face, wide tracking (0.08em), plus a monogram: an "E" built from three horizontal strokes of decreasing length (an echo fading). Build both as inline SVG, currentColor, plus favicon set (svg, 32px png, 180px apple-touch, maskable 512px) and a 1200x630 OG template.
VOICE: unchanged. Senior strategist talking to a peer: calm, precise, a little direct. Short sentences carry the weight. Concrete over abstract. Admit limits. Banned: delve, leverage, unlock, seamless, robust, cutting-edge, game-changer, transformative, elevate, empower, supercharge, skyrocket, "not just X but Y", rhetorical-question openers, summary endings, exclamation marks, emoji. French written natively with "vous", never translated literally; banned: « n'hésitez pas », « au cœur de », « véritable levier », « dans un monde en constante évolution ».
</brand>

<palette name="Basalt, Limestone, Molten">
Story: basalt is cooled lava; limestone is the stone of Fès; molten is the heat still inside the rock. Two colors do 90% of the work. Molten appears only on the thing to click and on rare signal details.

Dark is the DEFAULT theme (cinematic, best for video). Light is a full, designed alternative, not an inversion. Replace every Ink & Ember token and every hard-coded color in the repo; delete the old values.

```css
:root, :root[data-theme="dark"] {
  color-scheme: dark;
  --bg: #0E0F11;
  --surface: #17191C;
  --surface-2: #22252A;
  --ink: #EDE6DA;
  --ink-muted: #A8A29A;
  --line: rgb(237 230 218 / 0.10);
  --accent: #FF5A1F;
  --accent-hover: #FF7A47;
  --on-accent: #0E0F11;
  --accent-text: #FF5A1F;
  --glow: rgb(255 90 31 / 0.28);
  --grain-opacity: 0.05;
}
:root[data-theme="light"] {
  color-scheme: light;
  --bg: #EDE6DA;
  --surface: #F6F1E8;
  --surface-2: #E2D9CA;
  --ink: #0E0F11;
  --ink-muted: #57534E;
  --line: rgb(14 15 17 / 0.12);
  --accent: #FF5A1F;
  --accent-hover: #FF7A47;
  --on-accent: #0E0F11;
  --accent-text: #B8360A;
  --glow: rgb(255 90 31 / 0.18);
  --grain-opacity: 0.035;
}
@media (prefers-color-scheme: light) {
  :root:not([data-theme]) {
    color-scheme: light;
    --bg: #EDE6DA;
    --surface: #F6F1E8;
    --surface-2: #E2D9CA;
    --ink: #0E0F11;
    --ink-muted: #57534E;
    --line: rgb(14 15 17 / 0.12);
    --accent-text: #B8360A;
    --glow: rgb(255 90 31 / 0.18);
    --grain-opacity: 0.035;
  }
}
```
Dark is the default: a visitor with no system preference and no saved choice gets dark. Respect an explicit system light preference until the visitor toggles.

Verified contrast, do not weaken: dark ink on bg 15.5:1, muted 7.6:1, accent text on bg 6.2:1, accent on surface-2 4.9:1, button text (#0E0F11 on #FF5A1F) 6.2:1. Light ink on bg 15.5:1, muted 6.2:1, accent-text #B8360A on bg 4.7:1 and on surface 5.2:1. Never white text on the accent (2.8:1 fails). Never #FF5A1F as text in light mode (2.5:1 fails). In light mode, accent buttons get a 1px var(--ink) at 12% inner border so their edge holds against limestone.

The ONE-ROLE RULE: each theme is coherent. No section renders in the opposite theme's tokens. Depth comes from surface steps, imagery, light and grain, never from dropping a dark band into a light page.

Type: keep the self-hosted display face if it has character at 9rem; otherwise pair a high-contrast editorial serif for display (one weight, italic for emphasis) with the existing sans for body and the existing mono for labels. Self-host, subset to Latin + French accents, font-display swap, preload the display face only.
</palette>

<phase id="0" name="rename_and_cleanup">
1. Rename everywhere: titles, meta, OG, Twitter, JSON-LD (Organization name, url https://echolith.studio, logo, sameAs), sitemap, robots.txt, canonicals, hreflang, llms.txt, footer, wordmark, favicon, OG images, email addresses in copy (contact@echolith.studio), every hard-coded kortexlab.me URL in articles and data files, GA4 event params, Cal.com links (keep the cal.com/hamza-bentarhlia host; rename event titles in copy only). Grep `kortex` (case-insensitive) to zero in shipped files except the product's internal agent names if you deliberately keep them (OVERLORD, GHOST, SWARM, TITAN stay).
2. Canonical host: `https://echolith.studio` (apex, no www). Update the GitHub Pages `CNAME` file to `echolith.studio` in this branch.
3. ARABIC REMOVED: delete the /ar/ tree, every ar_MA locale tag, every Arabic hreflang, the "3 languages" claim. Generate `docs/launch/ar-redirects.csv` mapping every removed /ar/ URL to its English equivalent (or the closest hub) for the redirect layer. Site is EN (x-default) + FR, reciprocal hreflang on every page pair.
4. URL map: `docs/launch/url-map.csv` listing every old kortexlab.me URL and its new echolith.studio URL. Paths stay identical except /ar/. This is the source of truth for launch redirects.
</phase>

<phase id="1" name="visual_world">
Rebuild every template's anatomy. Rules from earlier briefs still hold: card grids get full-width headings above them with minmax(280px,1fr) cards; asymmetric splits only for single visuals; section rail without any container blob, hidden below 1440px; zero horizontal scroll at any width.

1. HERO, the signature moment: a full-viewport WebGL scene, "the echo stone". A slab of dark basalt texture (procedural noise shader, no image download) under raking light. The visitor's pointer (or a slow autonomous path on touch) sends ripples through the stone like sound through water; ripples carry a faint molten rim light. The headline "What you say, set in stone." sits above it and its words settle with a subtle echo: each word appears, then a ghost copy at 8% opacity offsets 6px and fades, once. Write it on raw WebGL or OGL (under 12 KB gzipped for the hero bundle), 30fps cap on mobile, devicePixelRatio capped at 1.5, pauses off-screen and on hidden tab. Fallback for no-WebGL, reduced motion and no-JS: a pre-rendered still of the stone (AVIF + WebP + JPEG, under 120 KB) with the static headline.
2. VIDEO LAYER: a reusable `<video>` component: muted, playsinline, loop, preload="none", poster required, lazy-started by IntersectionObserver, paused when off-screen, never autoplays under reduced motion or Save-Data, captions file supported for any video with speech. Encode pipeline in `scripts/encode-media.sh` with ffmpeg: AV1 (libsvtav1) + H.264 fallback (`-preset veryfast`), 1080p and 720p variants, each loop under 2.5 MB, faststart. Use it for: a 6-10s ambient loop behind the Fès story band; a screen recording of the client dashboard walking through a deliverable (record it yourself with Playwright from the existing demo-data dashboard, labeled "Example"); short loops inside the "What you receive" cards showing each asset being built.
3. PHOTOGRAPHY: create `media/manifest.json` (file, alt EN, alt FR, credit, license, source URL, usage). Every image must have a verifiable license: the owner's own photos, or Unsplash/Pexels images whose license page you record in the manifest. Allowed subjects: stone, carved plaster, Fès architecture and texture, hands at work on craft, studio and desk scenes without identifiable faces. Forbidden: stock people posed as clients, team or testimonials; logos of companies that are not clients; any photo of a public figure. Treatment: unified grade via a CSS or build-time duotone toward basalt/limestone with molten highlights, so all photography looks like one shoot. Responsive srcset, AVIF/WebP, explicit width/height, lazy except the LCP image. If you cannot fetch licensed images from this environment, build the photo slots so the page is complete without them (procedural stone/texture renders fill the slot) and list the exact shots needed in NEEDS_HUMAN.
4. MATERIALITY: a fine grain overlay at --grain-opacity, a single moving light source (a soft radial glow that follows scroll position down the page, as if the reader carries a lamp across stone), hairline rules that draw on scroll, and engraved-type details: section numbers set like chisel marks in the mono face at large size and 6% opacity behind section headings.
5. THEME TOGGLE: header control, no-flash boot, dark default, the stone shader and media recolor/regrade per theme.
</phase>

<phase id="2" name="motion">
Keep the full motion system from previous briefs (reveals, word-by-word display headings, magnetic buttons, card tilt, cursor-following card glow, odometer counters, underline draws, sliding nav indicator, View Transitions, accordion animation, reading progress, sticky TOC) and add:
1. Echo text: display headings reveal with the one-time echo ghost (as in the hero). Used on section headings site-wide, never on body text.
2. Scroll story on /how-it-works/: the five stages told as one pinned stage (CSS sticky, native scroll speed) where a source "stone" splits into asset fragments that fly to their positions as the visitor scrolls: an SVG/Canvas choreography driven by scroll-timeline, with a step counter. Reduced motion: a static annotated diagram.
3. Asset fan on the home page: the deliverable cards fan out from a single stack as the section enters, then become a horizontally draggable row (scroll-snap, inertia, keyboard arrows).
4. Magnetic cursor ring on desktop that grows over interactive elements and shows a one-word verb ("Play", "Drag", "Open") over media and draggable rows. Hidden on touch and under reduced motion; never replaces the native cursor for text selection.
5. Page transitions: View Transitions with the wordmark morphing between header positions and a 300ms stone-dust wipe (clip-path) between pages.
6. Sound: none. No autoplaying audio, ever.
Budget: total JS under 90 KB gzipped site-wide including the WebGL hero; per-page lazy loading; Lighthouse mobile Performance 85+ on the home (WebGL deferred until after LCP), 90+ everywhere else; Accessibility 100; CLS under 0.02. Everything works without JS. `prefers-reduced-motion` and `Save-Data` disable shader animation, video autoplay and scroll choreography: verified in Playwright. Update `docs/audit/motion-inventory.md` with every effect: page, trigger, properties, duration, reduced-motion behavior.
</phase>

<phase id="3" name="content">
English first, French written natively for every page and article. Every article: direct answer up top, one concrete example per section, FAQ with matching FAQPage JSON-LD, sources list with links you opened, dated "Last updated", author block, 3-5 internal links, topic-matched CTA (audit for tactical, call for strategic).
1. Rewrite the home, how-it-works, pricing, about, audit and contact copy for the Echolith brand and story. Keep every price and factual claim; asset counts stay consistent with the plans from one data file.
2. Translate and natively adapt all existing English articles to French where a French version does not exist yet.
3. Write 8 new articles, EN + FR:
   - `ai-search-is-a-citation-economy`: why being repeated beats being ranked.
   - `the-anatomy-of-a-cited-page`: what pages AI engines quote actually have in common (structure, claims, sources), with an annotated example page you build.
   - `founder-voice-is-the-moat`: why expertise in the founder's own words is harder to copy than content volume.
   - `geo-for-francophone-markets`: getting cited in French answers (France, Belgium, Switzerland, Québec, Maghreb).
   - `from-sales-call-to-content`: turning recorded sales and discovery calls into FAQ and comparison pages, with consent and privacy rules stated.
   - `content-decay-in-ai-answers`: how citations fade and the refresh cadence we use.
   - `b2b-buyer-questions-map`: how to collect the 40 questions your buyers actually ask AI.
   - `what-we-refuse-to-publish`: the editorial lines Echolith will not cross. Honest, opinionated, short.
4. Glossary: every term in EN and FR; add 6 terms if missing: answer engine optimization, citation share, source authority, prompt-level demand, entity consistency, AI Overviews.
5. A new interactive page `/stone/` ("The echo test"): the visitor pastes a paragraph of their own writing; client-side only, nothing sent anywhere, it scores it against plain citation-readiness heuristics you define and document on the page (direct answer present, specific claims, named sources, numbers with context, question-shaped headings) and highlights what to fix. State clearly on the page that it is a heuristic, not an AI engine. Lead capture after the result, optional.
</phase>

<phase id="4" name="launch_runbook">
Write `docs/launch/RUNBOOK.md` for the owner, exact clicks and values, in order, for launch day:
1. Name.com: echolith.studio DNS: 4 A records for @ to GitHub Pages (185.199.108.153, .109.153, .110.153, .111.153) and AAAA records (2606:50c0:8000::153, 8001::153, 8002::153, 8003::153); CNAME www to the GitHub Pages user host. Enable auto-renew and registrar lock; note the year-two renewal price.
2. GitHub Pages: merge `echolith`, set custom domain echolith.studio, wait for DNS check, enforce HTTPS.
3. Old domain redirects via Cloudflare (free): add kortexlab.me to Cloudflare, switch Namecheap nameservers to Cloudflare's, recreate needed DNS records proxied, then one Single Redirect rule: hostname in {kortexlab.me, www.kortexlab.me} → dynamic `concat("https://echolith.studio", http.request.uri.path)`, 301, preserve query string; plus a rule list for every /ar/ path from ar-redirects.csv pointing to its English target. Keep kortexlab.me registered and auto-renewing for at least 12 months.
4. Verification commands: curl -I for 10 sample old URLs showing 301 to the matching new URL; curl -I https://echolith.studio/ showing 200.
5. Search Console: add a Domain property for echolith.studio (TXT record at Name.com), submit the sitemap, then in the old kortexlab.me property run Settings → Change of address to echolith.studio. Bing Webmaster: add the site, submit sitemap, use Site Move. Request indexing on home, pricing, audit, blog.
6. Services: email for contact@echolith.studio with forwarding from the old address; Pageclip allowed domains; GA4 data stream URL; Cal.com event titles; LinkedIn page name and URL; any directory profiles.
</phase>

<verification>
`docs/audit/ECHOLITH-REPORT.md` with real outputs:
1. Playwright video recordings of a full scroll of home and how-it-works in dark and light; a reduced-motion run asserting no animation and no video playback; a no-JS run showing all content.
2. Screenshots of every template at 375/768/1024/1440/1920 in both themes; review each yourself for overflow, squeezed grids, theme bleed, clipped type, rail collisions, horizontal scroll (assert scrollWidth <= innerWidth at every width).
3. Grep to zero in shipped files: kortex (except deliberate agent names), kortexlab, ar_MA, lang="ar", TODO, lorem, bracket placeholders, href="#".
4. JSON-LD validation per template; hreflang EN/FR reciprocity; sitemap URLs all 200 and indexable on the built output.
5. Media audit: manifest complete, every image licensed and credited, every video under 2.5 MB with a poster, total home-page weight table.
6. Lighthouse mobile table for home, pricing, one article, /stone/.
7. url-map.csv and ar-redirects.csv complete: every old URL accounted for.
</verification>

<needs_human>
1. Trademark clearance for "Echolith" in TMview, USPTO and OMPIC, classes 35 and 42, before launch day.
2. Founder photos (2-3, natural light, not corporate headshots) and any real Fès photography you shot yourself.
3. Approval of the hero shader and the monogram before launch.
4. Launch-day runbook execution: DNS, Cloudflare, Search Console change of address, Bing Site Move, email, Pageclip, GA4, LinkedIn.
5. VAT position on displayed prices (unchanged from before).
</needs_human>

<final_output>
Reply with: the brand system summary (palette, type, monogram), the signature-moment description with its fallback, the motion inventory, a list of new and rewritten pages and articles with EN and FR URLs, the media manifest summary and the list of shots still needed, Lighthouse and bundle tables, the NEEDS_HUMAN list, and the runbook path. No process recap.
</final_output>
