# Echolith launch runbook

For launch day. Do the steps in order. Nothing here has been done yet: the `echolith` branch is pushed but not merged, and no DNS has been touched.

Values used below:

| What | Value |
|---|---|
| New domain | `echolith.studio` (apex is canonical, `www` redirects to it) |
| Old domain | `kortexlab.me` and `www.kortexlab.me` |
| GitHub repo | `hamzabentarhlia/kortex` |
| GitHub Pages user host | `hamzabentarhlia.github.io` |
| Redirect lists | `docs/launch/url-map.csv` (every old URL), `docs/launch/ar-redirects.csv` (every removed /ar/ URL), `docs/launch/cloudflare-bulk-redirects.csv` (ready to import) |

## 0. Before launch day

1. Trademark clearance for "Echolith" in TMview, USPTO and OMPIC, classes 35 and 42. Do not launch until this is clear.
2. Approve the hero shader and the monogram on the branch preview.
3. Lower the TTL of the current `kortexlab.me` records at Namecheap to 300 seconds, at least 24 hours before launch.
4. Re-verify the old Search Console property by DNS. Today it is verified by the HTML file `google36dc0a491c6047de.html`, which stops being reachable on `kortexlab.me` once the domain redirects. Search Console, the `kortexlab.me` property, Settings, Ownership verification, Add verification method, Domain name provider: copy the TXT value and add it at Namecheap now. Cloudflare imports it in step 3.1. Without a working verification, the change of address in step 5 cannot run.

## 1. Name.com: DNS for echolith.studio

Name.com, My Domains, `echolith.studio`, Manage DNS Records. Delete any parking records Name.com created (A, CNAME or URL forwarding on `@` and `www`), then add:

| Type | Host | Answer | TTL |
|---|---|---|---|
| A | (blank, the apex) | `185.199.108.153` | 300 |
| A | (blank) | `185.199.109.153` | 300 |
| A | (blank) | `185.199.110.153` | 300 |
| A | (blank) | `185.199.111.153` | 300 |
| AAAA | (blank) | `2606:50c0:8000::153` | 300 |
| AAAA | (blank) | `2606:50c0:8001::153` | 300 |
| AAAA | (blank) | `2606:50c0:8002::153` | 300 |
| AAAA | (blank) | `2606:50c0:8003::153` | 300 |
| CNAME | `www` | `hamzabentarhlia.github.io` | 300 |

Then, still in Name.com for `echolith.studio`:

1. Turn on auto-renew.
2. Turn on the registrar lock (transfer lock).
3. Write down the year-two renewal price shown on the renewal screen. It was not verified while preparing this runbook, and `.studio` renewals are often priced above the first year.

## 2. GitHub Pages

1. Open the pull request from `echolith` into `main` and merge it. This deploys the new site with `CNAME` set to `echolith.studio`.
2. Repository, Settings, Pages. Under Custom domain, confirm it reads `echolith.studio` (type it and Save if it does not).
3. Wait for the DNS check to pass (green tick). This can take from a few minutes to an hour after step 1.
4. Tick Enforce HTTPS once it becomes available (the certificate can take up to 24 hours).
5. Check: `https://echolith.studio/` loads, `https://www.echolith.studio/` redirects to it.

## 3. Old domain: redirects through Cloudflare (free plan)

### 3.1 Move kortexlab.me to Cloudflare

1. Cloudflare dashboard, Add a domain, `kortexlab.me`, Free plan.
2. Cloudflare imports existing records. Keep every MX and TXT record (email, SPF, DKIM, the Google site verification). Delete the old A, AAAA and CNAME records that point to GitHub Pages.
3. Add the records the redirect needs, both Proxied (orange cloud):

| Type | Name | Content | Proxy |
|---|---|---|---|
| A | `@` | `192.0.2.1` | Proxied |
| CNAME | `www` | `kortexlab.me` | Proxied |

`192.0.2.1` is a reserved documentation address. Traffic never reaches it, because Cloudflare answers with the redirect first.

4. Namecheap, Domain List, `kortexlab.me`, Manage, Nameservers: choose Custom DNS and enter the two nameservers Cloudflare shows. Save.
5. Wait for Cloudflare to show the zone as Active.

### 3.2 The /ar/ and renamed comparison URLs (Bulk Redirects)

1. Cloudflare, account level (not the zone), Bulk Redirects, Create bulk redirect list. Name: `echolith-legacy`.
2. Import CSV: `docs/launch/cloudflare-bulk-redirects.csv`. It has no header row; the columns are source URL, target URL, status code (301), preserve query string (TRUE), include subdomains (TRUE), subpath matching (FALSE), preserve path suffix (FALSE). 56 entries: the 47 old `/ar/` pages, `/ar` without its slash, and the 8 renamed `compare/kortex-vs-*` pages.
3. Create a bulk redirect rule that uses the `echolith-legacy` list. Deploy.

### 3.3 Everything else (one Single Redirect)

Zone `kortexlab.me`, Rules, Redirect Rules, Create rule. Name: `to-echolith`.

- When incoming requests match (Edit expression):

```
(http.host in {"kortexlab.me" "www.kortexlab.me"}) and not starts_with(http.request.uri.path, "/ar/") and http.request.uri.path ne "/ar" and not starts_with(http.request.uri.path, "/compare/kortex-vs-")
```

- Then: Dynamic redirect, expression `concat("https://echolith.studio", http.request.uri.path)`, status code 301, Preserve query string ticked.
- Deploy.

The two exclusions leave the `/ar/` and `kortex-vs` paths to the bulk list from 3.2, so each goes straight to its final URL in one hop. Every other path keeps its path on the new domain, which matches `docs/launch/url-map.csv` line for line.

### 3.4 Keep the old domain

At Namecheap, keep `kortexlab.me` registered with auto-renew on for at least 12 months after launch. Removing it would break every old link and the change of address in Search Console.

## 4. Verify

Run from any terminal once Cloudflare is active and GitHub Pages serves the new domain.

```
curl -sI https://echolith.studio/ | head -1
curl -sI https://www.echolith.studio/ | grep -i '^location'
for u in \
  https://www.kortexlab.me/ \
  https://kortexlab.me/pricing/ \
  https://www.kortexlab.me/fr/how-it-works/ \
  https://www.kortexlab.me/blog/measure-ai-citations/ \
  https://www.kortexlab.me/fr/glossary/entity/ \
  https://www.kortexlab.me/compare/kortex-vs-chatgpt/ \
  https://www.kortexlab.me/ar/ \
  https://www.kortexlab.me/ar/pricing/ \
  "https://www.kortexlab.me/audit/?utm_source=test" \
  https://www.kortexlab.me/tarifs.html ; do
  printf '%s -> ' "$u"; curl -sI "$u" | awk 'tolower($1)=="location:"{print $2} /^HTTP/{printf "%s ", $2}'; echo
done
```

Expected:

| Old URL | Status | Location |
|---|---|---|
| `https://echolith.studio/` | 200 | |
| `https://www.echolith.studio/` | 301 | `https://echolith.studio/` |
| `https://www.kortexlab.me/` | 301 | `https://echolith.studio/` |
| `https://kortexlab.me/pricing/` | 301 | `https://echolith.studio/pricing/` |
| `https://www.kortexlab.me/fr/how-it-works/` | 301 | `https://echolith.studio/fr/how-it-works/` |
| `https://www.kortexlab.me/blog/measure-ai-citations/` | 301 | `https://echolith.studio/blog/measure-ai-citations/` |
| `https://www.kortexlab.me/fr/glossary/entity/` | 301 | `https://echolith.studio/fr/glossary/entity/` |
| `https://www.kortexlab.me/compare/kortex-vs-chatgpt/` | 301 | `https://echolith.studio/compare/echolith-vs-chatgpt/` |
| `https://www.kortexlab.me/ar/` | 301 | `https://echolith.studio/` |
| `https://www.kortexlab.me/ar/pricing/` | 301 | `https://echolith.studio/pricing/` |
| `https://www.kortexlab.me/audit/?utm_source=test` | 301 | `https://echolith.studio/audit/?utm_source=test` |
| `https://www.kortexlab.me/tarifs.html` | 301 | `https://echolith.studio/tarifs.html` (then a noindex page that sends to `/fr/pricing/`) |

If a line is wrong, check the rule order in 3.2 and 3.3 before changing anything else.

## 5. Search engines

### Google Search Console

1. Add property, Domain, `echolith.studio`. Copy the TXT value Google shows.
2. Name.com, `echolith.studio`, Manage DNS Records: add a TXT record on the apex with that value. Back in Search Console, Verify.
3. Sitemaps: submit `https://echolith.studio/sitemap.xml`.
4. Open the old `kortexlab.me` property (verified by the TXT record from step 0.4, kept in step 3.1). Settings, Change of address, choose `echolith.studio`, run the checks, Confirm. The redirects from step 3 must be live first.
5. URL Inspection, Request indexing for: `https://echolith.studio/`, `/pricing/`, `/audit/`, `/blog/`.

### Bing Webmaster Tools

1. Add site `https://echolith.studio` (import from Search Console is the quickest verification).
2. Sitemaps: submit `https://echolith.studio/sitemap.xml`.
3. In the old `kortexlab.me` site: Configuration, Site Move, move to `echolith.studio`.

## 6. Services to update

| Service | Change |
|---|---|
| Email | Create `contact@echolith.studio` (Name.com email or forwarding). Forward `contact@kortexlab.me` to it, and keep the old MX records live in Cloudflare so the old address keeps working. |
| Pageclip | Add `echolith.studio` to the allowed domains of both forms (contact and leads). Keep `kortexlab.me` until the redirect has run for a month. |
| GA4 | Admin, Data streams, the web stream: change the URL to `https://echolith.studio`. Same measurement ID `G-4440VPDMPW`, no code change needed. |
| Cal.com | Rename the event titles to Echolith. The host `cal.com/hamza-bentarhlia` stays. |
| LinkedIn | Company page name to Echolith, website URL to `https://echolith.studio`. Founder headline and featured links. |
| Directories and profiles | Every listing that names KORTEX or links `kortexlab.me`: same name, founder, city and one-line description everywhere (see the entity consistency glossary entry). |
| IndexNow | The `IndexNow` workflow submits the sitemap automatically two minutes after the merge. If HTTPS on `echolith.studio` was not ready by then, the submission fails harmlessly: re-run it from Actions, IndexNow, Run workflow, after step 2.4. The key file is served at the new domain root. |

## Rollback

If something breaks badly on launch day: in Cloudflare, disable the `to-echolith` rule and the bulk redirect rule; at Namecheap, put the nameservers back to Namecheap's default with the old records (A records to the GitHub Pages IPs and `www` CNAME to `hamzabentarhlia.github.io`); in GitHub, revert the merge commit so `CNAME` reads `www.kortexlab.me` again and set the Pages custom domain back. Search Console's change of address can be cancelled from the same screen.
