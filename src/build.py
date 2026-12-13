import datetime
import hashlib
import html
import json
import os
import re
import subprocess
import unicodedata
import urllib.parse
from pathlib import Path

import art
import visuals
import brand

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
DOMAIN = "https://echolith.studio"
LANGS = ["en", "fr"]
PREFIX = {"en": "", "fr": "/fr"}
LOCALE = {"en": "en_US", "fr": "fr_FR"}
LANG_NAME = {"en": "English", "fr": "Français"}
LANG_SHORT = {"en": "EN", "fr": "FR"}
LANG_ENGLISH = {"en": "English", "fr": "French"}
EMAIL = "contact@echolith.studio"
LINKEDIN = "https://www.linkedin.com/in/hamza-bentarhlia/"
GA_ID = "G-4440VPDMPW"
CAL_LINK = "hamza-bentarhlia"
CAL_URL = "https://cal.com/" + CAL_LINK
SITE = json.loads((Path(__file__).resolve().parent.parent / "data" / "site.json").read_text(encoding="utf-8"))
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DEMO = json.loads((DATA_DIR / "demo.json").read_text(encoding="utf-8"))
ENGINES = json.loads((DATA_DIR / "engines.json").read_text(encoding="utf-8"))
NUM_WORD = {"en": ["zero", "one", "two", "three", "four", "five", "six", "seven"], "fr": ["zéro", "un", "deux", "trois", "quatre", "cinq", "six", "sept"]}


def engines_list(lang):
    e = ENGINES["engines"]
    return ", ".join(e[:-1]) + (" et " if lang == "fr" else " and ") + e[-1]


def engines_macros(body, lang):
    n = len(ENGINES["engines"])
    badges = "".join(f"<li>{e}</li>" for e in ENGINES["engines"])
    return body.replace("{{engines}}", engines_list(lang)).replace("{{engines-n}}", NUM_WORD[lang][n]).replace("{{Engines-n}}", NUM_WORD[lang][n].capitalize()).replace("{{engines-badges}}", f'<ul class="engine-row" role="list">{badges}</ul>')
PAGECLIP = "https://send.pageclip.co/"
CONTACT_ACTION = PAGECLIP + SITE["contactFormKey"]
LEADS_ACTION = PAGECLIP + (SITE["leadsFormKey"] or SITE["contactFormKey"])
INDEXNOW_KEY = "6f1c9b2e8a4d47f3b0e5c7a19d2f4e83"
BUILD_DATE = "2026-10-18"

PAGES = {
    "home": "/",
    "how-it-works": "/method/",
    "solutions": "/solutions/",
    "b2b": "/solutions/b2b/",
    "creators": "/solutions/creators/",
    "ecommerce": "/solutions/ecommerce/",
    "from-blog": "/solutions/from-a-blog/",
    "from-youtube": "/solutions/from-youtube/",
    "from-podcast": "/solutions/from-a-podcast/",
    "from-webinar": "/solutions/from-a-webinar/",
    "pricing": "/pricing/",
    "audit": "/audit/",
    "checklist": "/checklist/",
    "proof": "/proof/",
    "thanks": "/thanks/",
    "thanks-audit": "/thanks-audit/",
    "about": "/about/",
    "compare": "/compare/",
    "case-studies": "/case-studies/",
    "security": "/security/",
    "glossary": "/glossary/",
    "resources": "/resources/",
    "blog": "/blog/",
    "teardowns": "/teardowns/",
    "contact": "/contact/",
    "echo-test": "/echo-test/",
    "privacy": "/legal/privacy/",
    "terms": "/legal/terms/",
    "cookies": "/legal/cookies/",
    "login": "/login/",
    "404": "/404/",
}

HUBS = {"blog": "blog", "glossary": "glossary", "compare": "compare", "solutions": "solutions"}

for _file in sorted((Path(__file__).resolve().parent / "pages").glob("*/*/*.html")):
    _id = f"{_file.parent.name}/{_file.stem}"
    PAGES.setdefault(_id, f"/{_id}/")

UI = {
    "en": {
        "skip": "Skip to main content",
        "nav_label": "Main",
        "how": "Method",
        "solutions": "Solutions",
        "by_audience": "By audience",
        "by_source": "By source",
        "pricing": "Pricing",
        "resources": "Resources",
        "echo-test": "The echo test",
        "blog": "Blog",
        "teardowns": "Teardowns",
        "glossary": "Glossary",
        "compare": "Comparisons",
        "about": "About",
        "login": "Login",
        "book": "Book a strategy call",
        "see_pricing": "See pricing",
        "menu": "Open menu",
        "close": "Close menu",
        "theme": "Switch light and dark theme",
        "language": "Language",
        "b2b": ("B2B companies", "SaaS, consulting, services, industry"),
        "creators": ("Creators and experts", "YouTube, podcasts, coaching, teaching"),
        "ecommerce": ("E-commerce brands", "Products, categories, buying guides"),
        "from-blog": ("From a blog post", "Your best article, rebuilt"),
        "from-youtube": ("From a YouTube video", "Talks, tutorials, interviews"),
        "from-podcast": ("From a podcast", "Episodes and guest interviews"),
        "from-webinar": ("From a webinar", "Live sessions and recorded demos"),
        "footer_blurb": "What you say, set in stone. A GEO, SEO and content studio: one source becomes a month of pages that AI engines quote and search engines rank.",
        "footer_place": "Based in Fès, Morocco. Working with clients worldwide.",
        "fes_time": "Local time in Fès",
        "slots": "New client slots open this month",
        "col_product": "Product",
        "col_solutions": "Solutions",
        "col_resources": "Resources",
        "col_company": "Company",
        "contact": "Contact",
        "security": "Security and data",
        "privacy": "Privacy",
        "terms": "Terms",
        "cookies": "Cookies",
        "rights": "Echolith. All rights reserved.",
        "consent_label": "Cookie choice", "consent_text": "We use Google Analytics cookies to count visits, only if you agree. The site works the same either way.", "consent_more": "Cookie details", "consent_yes": "Accept", "consent_no": "Decline", "consent_settings": "Cookie settings",
        "cta_kicker": "Next step",
        "cta_title": "Make your expertise the answer",
        "cta_text": "Tell us where your expertise lives today. We show you where AI engines already mention your field, and what it would take for them to mention you.",
        "cta_terms": "No setup fees. No commitment.",
        "home_crumb": "Home",
        "photo_alt": "Hamza Bentarhlia, founder of Echolith",
        "book_note": "30 minutes. We ask the AI engines three of your buyers' questions, live, and show you who they cite.",
        "audit": "AI Citation Audit",
        "checklist": "GEO Audit Checklist",
        "proof": "Citation log",
        "audit_cta": "Get the AI Citation Audit, €490",
        "band_book": "Book a strategy call",
        "band_audit": "Get the AI Citation Audit, €490",
        "audit_cta_short": "AI Citation Audit, €490",
        "audit_note": "Credited in full against your first month on any plan.",
        "post_kicker": "Next step",
        "post_audit_title": "Want this tested on your own site?",
        "post_audit_text": "The AI Citation Audit tests your brand on 40 buyer questions in {{engines-n}} engines and tells you what to fix first. 490 euros, five business days, credited against your first month.",
        "post_call_title": "Want this applied to your own expertise?",
        "post_call_text": "Book a 30-minute call. We look at where AI engines mention your field today and what it would take for them to mention you.",
        "nl_title": "One GEO teardown, twice a month",
        "nl_text": "One teardown of how a real page gets cited in AI answers, and what changed in AI search. Twice a month, no filler.",
        "nl_label": "Work email",
        "nl_btn": "Subscribe",
        "nl_ok": "You are on the list. Check your inbox to confirm.",
        "nl_err": "That did not send. Check your connection and try again.",
        "nl_close": "Close",
    },
    "fr": {
        "skip": "Aller au contenu principal",
        "nav_label": "Principale",
        "how": "Méthode",
        "solutions": "Solutions",
        "by_audience": "Par profil",
        "by_source": "Par source",
        "pricing": "Tarifs",
        "resources": "Ressources",
        "echo-test": "Le test d'écho",
        "blog": "Blog",
        "teardowns": "Analyses",
        "glossary": "Glossaire",
        "compare": "Comparatifs",
        "about": "À propos",
        "login": "Connexion",
        "book": "Réserver un appel stratégique",
        "see_pricing": "Voir les tarifs",
        "menu": "Ouvrir le menu",
        "close": "Fermer le menu",
        "theme": "Basculer entre thème clair et sombre",
        "language": "Langue",
        "b2b": ("Entreprises B2B", "SaaS, conseil, services, industrie"),
        "creators": ("Créateurs et experts", "YouTube, podcasts, coaching, formation"),
        "ecommerce": ("Marques e-commerce", "Produits, catégories, guides d'achat"),
        "from-blog": ("À partir d'un article", "Votre meilleur article, reconstruit"),
        "from-youtube": ("À partir d'une vidéo YouTube", "Conférences, tutoriels, interviews"),
        "from-podcast": ("À partir d'un podcast", "Épisodes et interviews d'invités"),
        "from-webinar": ("À partir d'un webinaire", "Sessions live et démos enregistrées"),
        "footer_blurb": "Ce que vous dites, gravé dans la pierre. Un studio GEO, SEO et contenu : une source devient un mois de pages que les moteurs d'IA citent et que la recherche classe.",
        "footer_place": "Basé à Fès, au Maroc. Clients dans le monde entier.",
        "fes_time": "Heure locale à Fès",
        "slots": "Places clients ouvertes ce mois-ci",
        "col_product": "Offre",
        "col_solutions": "Solutions",
        "col_resources": "Ressources",
        "col_company": "Entreprise",
        "contact": "Contact",
        "security": "Sécurité et données",
        "privacy": "Confidentialité",
        "terms": "Conditions",
        "cookies": "Cookies",
        "rights": "Echolith. Tous droits réservés.",
        "consent_label": "Choix des cookies", "consent_text": "Nous utilisons les cookies de Google Analytics pour compter les visites, seulement si vous l'acceptez. Le site fonctionne de la même façon dans les deux cas.", "consent_more": "Détails sur les cookies", "consent_yes": "Accepter", "consent_no": "Refuser", "consent_settings": "Paramètres des cookies",
        "cta_kicker": "Prochaine étape",
        "cta_title": "Faites de votre expertise la réponse",
        "cta_text": "Dites-nous où vit votre expertise aujourd'hui. Nous vous montrons où les moteurs IA parlent déjà de votre domaine, et ce qu'il faudrait pour qu'ils parlent de vous.",
        "cta_terms": "Sans frais d'installation. Sans engagement.",
        "home_crumb": "Accueil",
        "photo_alt": "Hamza Bentarhlia, fondateur d'Echolith",
        "book_note": "30 minutes. Nous posons en direct trois questions de vos acheteurs aux moteurs d'IA et vous montrons qui ils citent.",
        "audit": "Audit de citations IA",
        "checklist": "Checklist d'audit GEO",
        "proof": "Journal des citations",
        "audit_cta": "Commander l'audit de citations IA, 490 €",
        "band_book": "Réserver un appel stratégique",
        "band_audit": "Commander l'audit de citations IA, 490 €",
        "audit_cta_short": "Audit de citations IA, 490 €",
        "audit_note": "Déduit en totalité de votre premier mois, quelle que soit l'offre.",
        "post_kicker": "Étape suivante",
        "post_audit_title": "Envie de le tester sur votre propre site ?",
        "post_audit_text": "L'audit de citations IA teste votre marque sur 40 questions d'acheteurs dans {{engines-n}} moteurs et vous dit quoi corriger en premier. 490 euros, cinq jours ouvrés, déduits de votre premier mois.",
        "post_call_title": "Envie de l'appliquer à votre propre expertise ?",
        "post_call_text": "Réservez un appel de 30 minutes. Nous regardons où les moteurs d'IA parlent aujourd'hui de votre domaine et ce qu'il faudrait pour qu'ils parlent de vous.",
        "nl_title": "Une analyse GEO, deux fois par mois",
        "nl_text": "L'analyse d'une vraie page citée dans les réponses d'IA, et ce qui a changé dans la recherche IA. Deux fois par mois, sans remplissage.",
        "nl_label": "E-mail professionnel",
        "nl_btn": "S'abonner",
        "nl_ok": "Vous êtes inscrit. Vérifiez votre boîte de réception pour confirmer.",
        "nl_err": "L'envoi a échoué. Vérifiez votre connexion et réessayez.",
        "nl_close": "Fermer",
    },
}

ICONS = {
    "arrow": '<path d="M4 12h15M13 6l6 6-6 6"/>',
    "check": '<path d="M4.5 12.5l5 5 10-11"/>',
    "minus": '<path d="M5 12h14"/>',
    "plus": '<path d="M12 4.5v15M4.5 12h15"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "chevron": '<path d="M6 9.5l6 6 6-6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "play": '<path d="M8 5v14l11-7z"/>',
    "pause": '<path d="M9 5.5v13M15 5.5v13"/>',
    "contrast": '<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 1 0 16z" fill="currentColor"/>',
    "doc": '<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 12h6M9 16h6"/>',
    "video": '<path d="M3 5h18v14H3zM10 9v6l5-3z"/>',
    "mic": '<path d="M9 3h6v11H9zM5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5L21 21"/>',
}
ICON_ALIAS = {"close": "x", "playtri": "play", "pausebars": "pause", "sun": "contrast", "moon": "contrast", "film": "video", "screen": "video", "slides": "video", "wave": "mic", "question": "search", "eye": "search", "target": "search", "chat": "doc", "quote": "doc", "mail": "doc", "send": "doc", "inbox": "doc", "pen": "doc", "marker": "doc", "code": "doc", "link": "doc", "columns": "doc"}


def icon_path(name):
    return ICONS.get(ICON_ALIAS.get(name, name), "")

LOGO = f'<svg class="mono" viewBox="0 0 32 32" fill="currentColor" aria-hidden="true">{brand.MONOGRAM_BARS}</svg>'
WORDMARK = f'<svg class="wm" viewBox="{brand.WORDMARK_VIEWBOX}" fill="currentColor" aria-hidden="true"><path id="wm-path" d="{brand.WORDMARK_PATH}"/></svg>'
WORDMARK_USE = f'<svg class="wm" viewBox="{brand.WORDMARK_VIEWBOX}" fill="currentColor" aria-hidden="true"><use href="#wm-path"/></svg>'


art.ICON_PATHS = ICONS
visuals.kit.ICONS = ICONS
visuals.kit.icon_path = icon_path


def icon(name, cls=""):
    path = icon_path(name)
    if not path:
        return ""
    c = f' class="{cls}"' if cls else ""
    return f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="square" stroke-linejoin="miter" aria-hidden="true">{path}</svg>'


def source_path(lang, pid):
    return SRC / "pages" / lang / f"{pid}.html"


_EXISTS = {}


def exists(lang, pid):
    key = (lang, pid)
    if key not in _EXISTS:
        path = source_path(lang, pid)
        draft = path.exists() and "\ndraft: yes\n" in path.read_text(encoding="utf-8").split("\n---\n", 1)[0] + "\n"
        _EXISTS[key] = path.exists() and (not draft or os.environ.get("KX_DRAFTS") == "1")
    return _EXISTS[key]


def url(lang, pid):
    return PREFIX[lang] + PAGES[pid]


def abs_url(lang, pid):
    return DOMAIN + url(lang, pid)


def available(pid):
    return [l for l in LANGS if exists(l, pid)]


ACTIVE_LANGS = list(LANGS)


def alternates(pid):
    return [l for l in available(pid) if l in ACTIVE_LANGS]


def asset_version(path):
    return hashlib.sha1(path.read_bytes()).hexdigest()[:8]


def minify_css(css):
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{}:;,>])\s*", r"\1", css)
    css = css.replace(";}", "}")
    return css.strip()


def parse_page(path):
    raw = path.read_text(encoding="utf-8")
    head, body = raw.split("\n---\n", 1)
    meta = {}
    for line in head.strip().splitlines():
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    return meta, body


def nav_item(lang, pid, current, label):
    if not exists(lang, pid):
        return ""
    cur = ' aria-current="page"' if pid == current else ""
    return f'<li><a class="nav-link" href="{url(lang, pid)}"{cur}>{label}</a></li>'


def menu_links(lang, groups, current):
    t = UI[lang]
    out = []
    for heading, ids in groups:
        items = []
        for pid in ids:
            if not exists(lang, pid):
                continue
            cur = ' aria-current="page"' if pid == current else ""
            value = t.get(pid)
            if isinstance(value, tuple):
                items.append(f'<a href="{url(lang, pid)}"{cur}>{value[0]}<span>{value[1]}</span></a>')
            else:
                items.append(f'<a href="{url(lang, pid)}"{cur}>{value}</a>')
        if items:
            if heading:
                out.append(f'<span class="menu-label">{heading}</span>')
            out.extend(items)
    return "".join(out)


def dropdown(lang, key, label, groups, current):
    links = menu_links(lang, groups, current)
    if not links:
        return ""
    menu = f'<div class="nav-menu" id="menu-{key}" hidden>{links}</div>'
    if exists(lang, key):
        cur = ' aria-current="page"' if current == key else ""
        return (
            f'<li class="nav-split"><a class="nav-link" href="{url(lang, key)}"{cur}>{label}</a>'
            f'<button class="nav-caret" type="button" aria-expanded="false" aria-controls="menu-{key}" data-menu-toggle aria-label="{label}">{icon("chevron")}</button>{menu}</li>'
        )
    return (
        f'<li><button class="nav-link" type="button" aria-expanded="false" aria-controls="menu-{key}" data-menu-toggle>{label}{icon("chevron")}</button>{menu}</li>'
    )


SOLUTION_GROUPS = lambda t: [(t["by_audience"], ["b2b", "creators", "ecommerce"]), (t["by_source"], ["from-blog", "from-youtube", "from-podcast", "from-webinar"])]
RESOURCE_GROUPS = [(None, ["resources", "blog", "echo-test", "glossary", "compare", "about"])]


def lang_links(lang, pid, mobile=False):
    out = []
    for l in alternates(pid):
        cur = ' aria-current="true"' if l == lang else ""
        if mobile:
            out.append(f'<a class="btn btn-ghost btn-sm" href="{url(l, pid)}" hreflang="{l}" lang="{l}"{cur}>{LANG_NAME[l]}</a>')
        else:
            out.append(f'<a href="{url(l, pid)}" hreflang="{l}" lang="{l}"{cur}>{LANG_NAME[l]}</a>')
    return "".join(out)


def header(lang, pid):
    t = UI[lang]
    items = [
        nav_item(lang, "how-it-works", pid, t["how"]),
        dropdown(lang, "solutions", t["solutions"], SOLUTION_GROUPS(t), pid),
        nav_item(lang, "pricing", pid, t["pricing"]),
        dropdown(lang, "resources", t["resources"], RESOURCE_GROUPS, pid),
    ]
    langs = ""
    if len(alternates(pid)) > 1:
        langs = (
            f'<div class="lang-switch"><button class="nav-link" type="button" aria-expanded="false" aria-controls="menu-lang" data-menu-toggle>'
            f'<span class="visually-hidden">{t["language"]}: </span>{LANG_SHORT[lang]}{icon("chevron")}</button>'
            f'<div class="nav-menu" id="menu-lang" hidden>{lang_links(lang, pid)}</div></div>'
        )
    login = f'<a class="btn btn-outline btn-sm" href="{url(lang, "login")}">{t["login"]}</a>' if exists(lang, "login") else ""
    book = book_href(lang)
    sol = menu_links(lang, SOLUTION_GROUPS(t), pid)
    res = menu_links(lang, RESOURCE_GROUPS, pid)
    mobile = []
    if exists(lang, "how-it-works"):
        mobile.append(f'<li><a href="{url(lang, "how-it-works")}">{t["how"]}</a></li>')
    for label, block in ((t["solutions"], sol), (t["resources"], res)):
        if block:
            links = re.findall(r'<a href="([^"]+)"[^>]*>([^<]+)', block)
            sub = "".join(f'<li class="mobile-sub"><a href="{h}">{x}</a></li>' for h, x in links)
            mobile.append(f'<li><span class="kicker" style="display:block;padding:22px 0 6px">{label}</span></li>{sub}')
    if exists(lang, "pricing"):
        mobile.append(f'<li><a href="{url(lang, "pricing")}">{t["pricing"]}</a></li>')
    if exists(lang, "contact"):
        mobile.append(f'<li><a href="{url(lang, "contact")}">{t["contact"]}</a></li>')
    mobile_langs = f'<div class="mobile-langs">{lang_links(lang, pid, True)}</div>' if len(available(pid)) > 1 else ""
    mobile_login = f'<a class="btn btn-outline" href="{url(lang, "login")}">{t["login"]}</a>' if exists(lang, "login") else ""
    return f'''<a class="skip-link" href="#main">{t["skip"]}</a>
<div class="thread" data-thread aria-hidden="true"></div>
<header class="site-header" data-header>
<nav class="nav-pill" aria-label="{t["nav_label"]}">
<a class="brand" href="{url(lang, "home")}" aria-label="Echolith">{LOGO}{WORDMARK}</a>
<ul class="nav-links">{"".join(items)}</ul>
<div class="nav-actions">{langs}
<button class="icon-btn" type="button" data-theme-toggle aria-pressed="false" aria-label="{t["theme"]}">{icon("sun", "theme-icon-light")}{icon("moon", "theme-icon-dark")}</button>
{login}<a class="btn btn-primary btn-sm" href="{book}" {BOOK_ATTRS} data-track="nav-book">{t["book"]}</a>
<button class="icon-btn nav-burger" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="{t["menu"]}" data-mobile-open>{icon("menu")}</button>
</div>
</nav>
<div class="mobile-menu" id="mobile-menu" hidden>
<button class="icon-btn mobile-close" type="button" aria-label="{t["close"]}" data-mobile-close>{icon("close")}</button>
<ul>{"".join(mobile)}</ul>
<div class="mobile-foot">{mobile_langs}{mobile_login}<a class="btn btn-primary" href="{book}" {BOOK_ATTRS} data-track="mobile-book">{t["book"]}</a></div>
</div>
</header>'''


def book_href(lang):
    return f"{CAL_URL}?lng={lang}"


BOOK_ATTRS = f'data-cal="{CAL_LINK}" rel="noopener"'


PHOTO = {
    "portrait": ("founder-portrait", [480, 608], (608, 760), "(min-width: 960px) 440px, 90vw"),
    "wide": ("founder-wide", [640, 1080], (1080, 608), "(min-width: 1200px) 1100px, 100vw"),
    "avatar": ("founder-avatar", [64, 128, 256], (256, 256), "88px"),
}


def photo(lang, kind, eager=False):
    base, widths, (w, h), sizes = PHOTO[kind]
    alt = UI[lang]["photo_alt"]
    srcset = lambda ext: ", ".join(f"/assets/img/{base}-{x}.{ext} {x}w" for x in widths)
    loading = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (
        f'<picture><source type="image/avif" srcset="{srcset("avif")}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{sizes}">'
        f'<img src="/assets/img/{base}-{widths[-1]}.jpg" srcset="{srcset("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {loading}></picture>'
    )


MEDIA = json.loads((OUT / "media" / "manifest.json").read_text(encoding="utf-8"))
VIDEOS = {v["name"]: v for v in MEDIA["videos"]}
OWNER_SLOTS = {o["slot"]: o for o in MEDIA.get("owner_slots", [])}
AV1_LEVEL = {1080: "av01.0.08M.08", 720: "av01.0.05M.08", 480: "av01.0.04M.08"}
VID_TEXT = {"en": ("Pause video", "Play video"), "fr": ("Mettre la vidéo en pause", "Lire la vidéo")}


def film_name(lang, slot):
    slot = slot.replace("{lang}", lang)
    if slot in VIDEOS and (OUT / "media" / "video" / f"{slot}-poster.jpg").exists():
        return slot
    fb = OWNER_SLOTS.get(slot, {}).get("fallback")
    return fb.replace("{lang}", lang) if fb else None


def video_parts(lang, name, mode=""):
    v = VIDEOS[name]
    hi, lo = v["heights"]
    src = lambda h, c: f'/media/video/{name}-{h}.{c}.mp4'
    sources = (
        f'<source src="{src(hi, "av1")}" data-h="{hi}" data-c="av1" type=\'video/mp4; codecs="{AV1_LEVEL[hi]}"\' media="(min-width: 1000px)">'
        f'<source src="{src(lo, "av1")}" data-h="{lo}" data-c="av1" type=\'video/mp4; codecs="{AV1_LEVEL[lo]}"\'>'
        f'<source src="{src(hi, "h264")}" data-h="{hi}" data-c="h264" type="video/mp4" media="(min-width: 1000px)">'
        f'<source src="{src(lo, "h264")}" data-h="{lo}" data-c="h264" type="video/mp4">'
    )
    deco = v["decorative"] or mode in ("hero", "cover")
    alt = v.get(f"alt_{lang}", "")
    a11y = 'aria-hidden="true" tabindex="-1"' if deco else f'aria-label="{html.escape(alt, quote=True)}"'
    light = f' data-light="{v["light"]}"' if v.get("light") else ""
    scrub = mode == "scrub"
    attrs = f'data-module="video" data-name="{name}"{light}{" data-vscrub" if scrub else ""}'
    poster = "" if mode == "hero" else f' poster="/media/video/{name}-poster.webp"'
    tag = f'<video muted playsinline{"" if scrub else " loop"} preload="none"{poster} width="{v["width"]}" height="{v["height"]}" {a11y}>{sources}</video>'
    pause, play = VID_TEXT[lang]
    btn = "" if scrub else f'<button class="vid-btn" type="button" data-vid-toggle aria-label="{pause}" data-play="{play}" data-pause="{pause}" hidden>{icon("pausebars", "i-pause")}{icon("playtri", "i-play")}</button>'
    cap = "" if mode in ("hero", "cover") else v.get(f"caption_{lang}", "")
    return attrs, tag, btn, cap, v["decorative"] or mode == "hero"


def video(lang, name, cls="", mode=""):
    if name.startswith("film-"):
        name = film_name(lang, name)
        if not name:
            return ""
    attrs, tag, btn, cap, bg = video_parts(lang, name, mode)
    chapters = "" if bg or mode == "scrub" else chapter_list(lang, VIDEOS[name].get("chapters", []), f"v-{name}")
    figcap = f"<figcaption>{html.escape(cap)}{chapters}</figcaption>" if cap or chapters else ""
    kind = " vid-bg" if bg else ""
    return f'<figure id="v-{name}" class="vid{kind}{" " + cls if cls else ""}" {attrs}>{tag}{btn}{figcap}</figure>'


def band(lang, slot):
    inner = video(lang, slot, "vid-band-v")
    return f'<div class="vid-band" data-band>{inner}</div>' if inner else ""


IMG_CONF = json.loads((DATA_DIR / "imagery.json").read_text(encoding="utf-8"))
IMAGES = {e["name"]: e for e in IMG_CONF["images"]}
IMG_DIR = OUT / "media" / "images"
IMG_INDEX = json.loads((IMG_DIR / "index.json").read_text(encoding="utf-8")) if (IMG_DIR / "index.json").exists() else {}
IMG_FOCAL = json.loads((IMG_DIR / "focal.json").read_text(encoding="utf-8")) if (IMG_DIR / "focal.json").exists() else {}
BLANK_GIF = "data:image/gif;base64,R0lGODlhAQABAIAAAP///wAAACH5BAEAAAAALAAAAAABAAEAAAICRAEAOw=="
COVER_POOL = ["sand-pour", "amphitheatre-water", "courtyard-line"]


def img_ready(name, crop):
    return crop in IMG_INDEX.get(name, {}).get("crops", {})


def pic(lang, name, crop, sizes, cls="", eager=False, deco=False, mobile=None, only=None):
    if not img_ready(name, crop):
        return ""
    e = IMAGES[name]
    c = IMG_INDEX[name]["crops"][crop]
    rw, rh = (int(x) for x in crop.split("x"))
    groups = []
    if mobile and img_ready(mobile[0], mobile[1]):
        groups.append((mobile[0], mobile[1], IMG_INDEX[mobile[0]]["crops"][mobile[1]], f"(max-width: {mobile[2]}px)"))
    groups.append((name, crop, c, ""))
    sources = []
    for n, cr, cd, wq in groups:
        for ext in ("avif", "webp"):
            for v in sorted((x for x in cd["lqip"] if not only or x in only), key=lambda v: v != "light"):
                ws = [w for w in cd["widths"] if ext == "avif" or w <= 1024]
                media = (wq + " and " if wq else "") + f"(prefers-color-scheme: {v})"
                dw = f' data-w="{wq}"' if wq else ""
                srcset = ", ".join(f"/media/images/{n}-{cr}-{v}-{w}.{ext} {w}w" for w in ws)
                sources.append(f'<source type="image/{ext}" data-m="{v}"{dw} media="{media}" srcset="{srcset}" sizes="{sizes}">')
    variants = [v for v in c["lqip"] if not only or v in only]
    fallback = f"/media/images/{name}-{crop}-dark-{c['jpeg']}.jpg" if "light" in variants else BLANK_GIF
    w = c["widths"][-1]
    h = round(w * rh / rw)
    alt = "" if deco else e.get(f"alt_{lang}") or e.get("alt_en", "")
    load = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    fx, fy = IMG_FOCAL.get(name, [0.5, 0.5])
    lq_d = c["lqip"].get("dark", "")
    lq_l = c["lqip"].get("light", lq_d)
    style = f"--fx:{fx * 100:.0f}%;--fy:{fy * 100:.0f}%;--ar:{rw}/{rh};--lq-l:url({lq_l});--lq-d:url({lq_d})"
    hide = ' aria-hidden="true"' if deco else ""
    donly = " im-dark-only" if variants == ["dark"] else ""
    tag = f'<img src="{fallback}" width="{w}" height="{h}" alt="{html.escape(alt, quote=True)}" sizes="{sizes}" {load}>'
    after = "<script>window.kxPic&&kxPic()</script>" if eager else ""
    lp = e.get("loop")
    loopv = video(lang, lp, "vid-loop", "hero") if lp and lp in VIDEOS and (OUT / "media" / "video" / f"{lp}-poster.jpg").exists() else ""
    return f'<figure class="im{donly}{" " + cls if cls else ""}" style="{style}" data-im="{name}"{hide}><picture>{"".join(sources)}{tag}</picture>{loopv}</figure>{after}'


def img_macro(lang, spec):
    parts = spec.split("|")
    name, crop = parts[0], parts[1]
    sizes = parts[2] if len(parts) > 2 and parts[2] else "(max-width: 900px) 100vw, 50vw"
    cls = parts[3] if len(parts) > 3 else ""
    flags = parts[4] if len(parts) > 4 else ""
    return pic(lang, name, crop, sizes, cls, eager="eager" in flags, deco="deco" in flags)


EXPLAINER = json.loads((DATA_DIR / "explainer.json").read_text(encoding="utf-8"))
XP_TEXT = {
    "en": {"eyebrow": "Founder explainer", "title": "How Echolith works, in Hamza's words", "lead": "A short video from the founder, with captions in English and French, chapters and the full transcript on this page.", "week": "Recording this week", "prep": "In preparation", "pending": "The video is not recorded yet. It will cover these five points, in this order.", "chapters": "Chapters", "transcript": "Transcript", "en": "English", "fr": "French", "alt": "Hamza Bentarhlia, founder of Echolith, explains how the studio works"},
    "fr": {"eyebrow": "Le fondateur explique", "title": "Comment fonctionne Echolith, par Hamza", "lead": "Une courte vidéo du fondateur, sous-titrée en anglais et en français, avec des chapitres et la transcription complète sur cette page.", "week": "Enregistrement cette semaine", "prep": "En préparation", "pending": "La vidéo n'est pas encore enregistrée. Elle couvrira ces cinq points, dans cet ordre.", "chapters": "Chapitres", "transcript": "Transcription", "en": "Anglais", "fr": "Français", "alt": "Hamza Bentarhlia, fondateur d'Echolith, explique le fonctionnement du studio"},
}


def vtt_cues(path):
    cues = []
    if not path.exists():
        return cues
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8").replace("\r", "")):
        lines = block.strip().split("\n")
        for i, line in enumerate(lines):
            m = re.match(r"(?:(\d+):)?(\d\d):(\d\d)\.(\d{3})\s+-->", line)
            if m:
                start = int(m.group(1) or 0) * 3600 + int(m.group(2)) * 60 + int(m.group(3)) + int(m.group(4)) / 1000
                text = re.sub(r"<[^>]+>", "", " ".join(l.strip() for l in lines[i + 1:] if l.strip()))
                if text:
                    cues.append((start, text))
                break
    return cues


def clock(sec):
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def chapter_list(lang, chapters, target):
    if not chapters:
        return ""
    label = XP_TEXT[lang]["chapters"]
    items = "".join(f'<li><button type="button" data-seek="{t:g}" data-for="{target}"><time>{clock(t)}</time>{html.escape(name)}</button></li>' for t, name in chapters)
    return f'<ol class="vid-ch" aria-label="{label}">{items}</ol>'


def explainer_ready(lang):
    name = f'{EXPLAINER["slot"]}-{lang}'
    return (OUT / "media" / "video" / f"{name}-720.h264.mp4").exists() and (OUT / "media" / "captions" / f'{EXPLAINER["slot"]}-{lang}.vtt').exists()


def explainer(lang):
    t = XP_TEXT[lang]
    slot = EXPLAINER["slot"]
    name = f"{slot}-{lang}"
    head = f'<div class="section-head"><span class="eyebrow">{t["eyebrow"]}</span><h2 id="xp-title">{t["title"]}</h2><p>{t["lead"]}</p></div>'
    if not explainer_ready(lang):
        week = EXPLAINER.get("planned_week") or ""
        live = bool(week) and 0 <= (datetime.date.fromisoformat(BUILD_DATE) - datetime.date.fromisoformat(week)).days < 7
        outline = "".join(f"<li>{html.escape(x)}</li>" for x in EXPLAINER[f"outline_{lang}"])
        return (
            f'<section class="section" id="explainer" aria-labelledby="xp-title"><div class="wrap">{head}'
            f'<div class="xp xp-pending"><div class="xp-frame"><p class="xp-state">{icon("video")}<span>{t["week"] if live else t["prep"]}</span></p><span class="xp-mark" aria-hidden="true">{FES_MARK}</span></div>'
            f'<div class="xp-side"><p>{t["pending"]}</p><ol class="xp-outline">{outline}</ol></div></div></div></section>'
        )
    caps = OUT / "media" / "captions"
    chapters = [(s, x) for s, x in vtt_cues(caps / f"{name}-chapters.vtt")]
    tracks = "".join(
        f'<track kind="captions" srclang="{l}" label="{t[l]}" src="/media/captions/{slot}-{l}.vtt"{" default" if l == lang else ""}>'
        for l in ("en", "fr") if (caps / f"{slot}-{l}.vtt").exists()
    )
    if chapters:
        tracks += f'<track kind="chapters" srclang="{lang}" src="/media/captions/{name}-chapters.vtt">'
    v = VIDEOS.get(name, {})
    w, h = v.get("width", 1280), v.get("height", 720)
    tag = (
        f'<video id="xp-video" controls playsinline preload="none" poster="/media/video/{name}-poster.webp" width="{w}" height="{h}" aria-label="{html.escape(t["alt"], quote=True)}">'
        f'<source src="/media/video/{name}-720.h264.mp4" type="video/mp4">{tracks}</video>'
    )
    cues = vtt_cues(caps / f"{name}.vtt")
    bounds = chapters or [(0, "")]
    parts = []
    for i, (start, title) in enumerate(bounds):
        end = bounds[i + 1][0] if i + 1 < len(bounds) else 1e9
        text = " ".join(c for s0, c in cues if start <= s0 < end)
        if text:
            parts.append((f"<h3>{html.escape(title)}</h3>" if title else "") + f"<p>{html.escape(text)}</p>")
    transcript = f'<details class="xp-tr" open><summary>{t["transcript"]}</summary>{"".join(parts)}</details>' if parts else ""
    return (
        f'<section class="section" id="explainer" aria-labelledby="xp-title"><div class="wrap">{head}'
        f'<div class="xp" data-name="{name}"><figure class="xp-player">{tag}</figure><div class="xp-side">{chapter_list(lang, chapters, "xp-video")}</div></div>{transcript}</div></section>'
    )


PAGE_VIDEOS = {}


def duration(name):
    v = VIDEOS.get(name, {})
    if v.get("seconds"):
        return float(v["seconds"])
    f = OUT / "media" / "video" / f"{name}-720.h264.mp4"
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout.strip()
        return round(float(out), 1)
    except (subprocess.SubprocessError, OSError, ValueError):
        return 0.0


def video_objects(lang, pid, body):
    page_url = abs_url(lang, pid)
    out = []
    for name in dict.fromkeys(re.findall(r'data-name="([a-z0-9-]+)"', body)):
        v = VIDEOS.get(name)
        if not v or v.get("decorative"):
            continue
        sec = duration(name)
        title = v.get(f"title_{lang}") or v.get("title") or v.get(f"caption_{lang}") or v.get("caption_en") or name
        desc = v.get(f"alt_{lang}") or v.get("alt_en") or title
        node = {
            "@type": "VideoObject",
            "@id": page_url + "#video-" + name,
            "name": title,
            "description": desc,
            "thumbnailUrl": [f"{DOMAIN}/media/video/{name}-poster.jpg"],
            "contentUrl": f'{DOMAIN}/media/video/{name}-{v["heights"][-1] if name.startswith(EXPLAINER["slot"]) else v["heights"][0]}.h264.mp4',
            "uploadDate": git_lastmod(OUT / "media" / "video" / f"{name}-poster.jpg") + "T00:00:00+00:00",
            "duration": f"PT{int(sec)}S",
            "inLanguage": lang,
            "publisher": {"@id": DOMAIN + "/#organization"},
        }
        chapters = [tuple(c) for c in v.get("chapters", [])]
        if name.startswith(EXPLAINER["slot"]):
            caps = OUT / "media" / "captions"
            chapters = vtt_cues(caps / f"{name}-chapters.vtt")
            text = " ".join(c for _, c in vtt_cues(caps / f"{name}.vtt"))
            if text:
                node["transcript"] = text
            node["author"] = {"@id": DOMAIN + "/#founder"}
        if chapters:
            node["hasPart"] = [
                {"@type": "Clip", "name": c, "startOffset": int(s0), "endOffset": int(chapters[i + 1][0]) if i + 1 < len(chapters) else int(sec), "url": f"{page_url}#t={int(s0)}"}
                for i, (s0, c) in enumerate(chapters)
            ]
        out.append(node)
    PAGE_VIDEOS[(lang, pid)] = out
    return out


SLOT_SIZES = [640, 1280, 1920]
FES_MARK = "FÈS · 34.03° N · 5.00° W"


def photo_slot(lang, slot, cls=""):
    found = [w for w in SLOT_SIZES if (OUT / "assets" / "img" / "owner" / f"{slot}-{w}.jpg").exists()]
    if not found:
        return f'<figure class="slot slot-stone{" " + cls if cls else ""}" aria-hidden="true"><span class="slot-mark">{FES_MARK}</span></figure>'
    from PIL import Image

    w, h = Image.open(OUT / "assets" / "img" / "owner" / f"{slot}-{found[-1]}.jpg").size
    meta = next((s for s in MEDIA["needed_shots"] if s["slot"] == slot), {})
    alt = html.escape(meta.get(f"alt_{lang}", ""), quote=True)
    srcset = lambda ext: ", ".join(f"/assets/img/owner/{slot}-{x}.{ext} {x}w" for x in found)
    sizes = "(min-width: 1200px) 1100px, 100vw"
    return (
        f'<figure class="slot grade{" " + cls if cls else ""}"><picture><source type="image/avif" srcset="{srcset("avif")}" sizes="{sizes}">'
        f'<source type="image/webp" srcset="{srcset("webp")}" sizes="{sizes}"><img src="/assets/img/owner/{slot}-{found[-1]}.jpg" srcset="{srcset("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" loading="lazy" decoding="async"></picture></figure>'
    )


def footer_lang(lang, pid, t):
    if len(alternates(pid)) < 2:
        return ""
    return f'<nav class="footer-lang" aria-label="{t["language"]}">{lang_links(lang, pid)}</nav>'


STUDIO = json.loads((DATA_DIR / "studio.json").read_text(encoding="utf-8"))


def studio_line(t):
    if not STUDIO.get("updated"):
        return ""
    return f'<p class="ambient-line" data-studio data-updated="{STUDIO["updated"]}" hidden>{t["slots"]}: <strong>{int(STUDIO["slotsOpen"])}</strong></p>'


def footer(lang, pid="home"):
    t = UI[lang]

    def col(title, entries):
        lis = "".join(f'<li><a href="{url(lang, pid)}">{label}</a></li>' for pid, label in entries if exists(lang, pid))
        return f'<div class="footer-col"><h2>{title}</h2><ul>{lis}</ul></div>' if lis else ""

    tup = lambda pid: t[pid][0]
    cols = [
        col(t["col_product"], [("how-it-works", t["how"]), ("pricing", t["pricing"]), ("audit", t.get("audit", "")), ("checklist", t.get("checklist", "")), ("proof", t.get("proof", "")), ("security", t["security"])]),
        col(t["col_solutions"], [(p, tup(p)) for p in ["b2b", "creators", "ecommerce", "from-blog", "from-youtube", "from-podcast", "from-webinar"]]),
        col(t["col_resources"], [("resources", t["resources"]), ("blog", t["blog"]), ("teardowns", t.get("teardowns", "")), ("glossary", t["glossary"]), ("compare", t["compare"])]),
        col(t["col_company"], [("about", t["about"]), ("contact", t["contact"]), ("login", t["login"])]),
    ]
    legal = "".join(f'<a href="{url(lang, p)}">{t[p]}</a>' for p in ["privacy", "terms", "cookies"] if exists(lang, p))
    return f'''<footer class="site-footer"><div class="rail-stop" aria-hidden="true"></div>
<div class="wrap">
<div class="footer-nl">{newsletter_block(lang, "footer", "footer")}</div>
<div class="footer-grid">
<div class="footer-brand"><a class="brand" href="{url(lang, "home")}" aria-label="Echolith">{LOGO}{WORDMARK_USE}</a><p>{t["footer_blurb"]}</p><p>{t["footer_place"]}</p>
<p class="ambient-line" data-fes hidden>{t["fes_time"]} <time data-fes-clock></time></p>{studio_line(t)}
<p><a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a class="text-link" href="{book_href(lang)}" {BOOK_ATTRS} data-track="footer-book">{t["book"]}</a></p>
<p><a class="text-link" href="{LINKEDIN}" rel="me noopener" target="_blank">LinkedIn</a></p></div>
{"".join(cols)}
</div>
<div class="footer-bottom"><span>&copy; 2026 {t["rights"]}</span>{footer_lang(lang, pid, t)}<nav aria-label="Legal">{legal}<button type="button" class="link-btn" data-consent-open>{t["consent_settings"]}</button></nav></div>
</div>

</footer>'''



CHECKLIST = json.loads((Path(__file__).resolve().parent.parent / "data" / "checklist.json").read_text(encoding="utf-8"))
CHECKLIST_FORM = {
    "en": {"label": "Work email", "btn": "Send me the checklist", "note": "One email with the PDF link, then the twice-monthly teardown. Unsubscribe any time.", "err": "That did not send. Check your connection and try again."},
    "fr": {"label": "E-mail professionnel", "btn": "Recevoir la checklist", "note": "Un e-mail avec le lien du PDF, puis l'analyse bimensuelle. Désinscription à tout moment.", "err": "L'envoi a échoué. Vérifiez votre connexion et réessayez."},
}


CK_TEXT = {
    "en": {"tick": "Tick what is already true on your site", "score": "{n} of {t} checks in place", "reset": "Start again", "b1": "Many gaps. A strategy call turns this into an order of work.", "b2": "A solid base with gaps. The AI Citation Audit shows which ones cost you citations.", "b3": "Most of it is in place. The audit tests whether engines cite you.", "c1": "Book a strategy call", "c2": "See the AI Citation Audit", "note": "Ticks stay in this tab and are not sent anywhere."},
    "fr": {"tick": "Cochez ce qui est déjà vrai sur votre site", "score": "{n} vérifications sur {t} en place", "reset": "Recommencer", "b1": "Beaucoup d'écarts. Un appel stratégique en fait un ordre de travail.", "b2": "Une base solide avec des écarts. L'audit de citations IA montre lesquels vous coûtent des citations.", "b3": "L'essentiel est en place. L'audit teste si les moteurs vous citent.", "c1": "Réserver un appel stratégique", "c2": "Voir l'audit de citations IA", "note": "Les cases restent dans cet onglet et ne sont envoyées nulle part."},
}


def checklist_items(lang):
    code = lang if lang in ("en", "fr") else "en"
    n = 0
    out = []
    for group in CHECKLIST["groups"]:
        items = []
        for c in CHECKLIST["checks"]:
            if c["group"] != group["id"]:
                continue
            n += 1
            items.append(f'<li><span class="ck-n">{n}</span><span>{html.escape(c[code]["title"])}</span></li>')
        out.append(f'<section class="glass card ck-group" aria-labelledby="ck-{group["id"]}"><h3 id="ck-{group["id"]}">{html.escape(group[code])}</h3><ol class="ck-list" start="{n - len(items) + 1}">{"".join(items)}</ol></section>')
    i18n = html.escape(json.dumps(CK_TEXT[code], ensure_ascii=False))
    return f'<div class="ck" data-module="checks" data-ix="checks" data-i18n="{i18n}" data-audit="{url(lang, "audit")}" data-book="{book_href(lang)}"><div class="grid grid-2 ck-grid">{"".join(out)}</div></div>'


def checklist_form(lang, place):
    code = lang if lang in ("en", "fr") else "en"
    f = CHECKLIST_FORM[code]
    NL_COUNTER[0] += 1
    fid = f"ck-{NL_COUNTER[0]}"
    thanks = url(lang, "thanks") + "?f=checklist"
    return (
        f'<form class="nl-form ck-form pageclip-form" action="{LEADS_ACTION}" method="post" data-lead-form data-form-name="checklist" data-track-form="checklist" data-thanks="{thanks}">'
        f'{lead_fields("checklist", lang, "checklist")}'
        f'<label class="visually-hidden" for="{fid}">{f["label"]}</label>'
        f'<div class="nl-row"><input id="{fid}" type="email" name="email" required autocomplete="email" inputmode="email" placeholder="{f["label"]}">'
        f'<button class="btn btn-primary pageclip-form__submit" type="submit" data-cta="checklist-{place}">{f["btn"]}</button></div>'
        f'<p class="form-note">{f["note"]}</p>'
        f'<p class="nl-status is-error" data-form-error hidden role="alert" data-msg="{f["err"]}"></p></form>'
    )


PROOF = json.loads((Path(__file__).resolve().parent.parent / "data" / "citations.json").read_text(encoding="utf-8"))
QUESTIONS = json.loads((Path(__file__).resolve().parent.parent / "data" / "questions.json").read_text(encoding="utf-8"))
RUN_FILES = sorted((Path(__file__).resolve().parent.parent / "data" / "runs").glob("run-[0-9][0-9][0-9].json"))


def load_runs():
    qtext = {q["id"]: q for q in QUESTIONS["questions"]}
    rows = []
    for f in RUN_FILES:
        run = json.loads(f.read_text(encoding="utf-8"))
        for r in run["results"]:
            q = qtext.get(r["q"], {})
            others = ", ".join(h for h in r.get("sources", []) if h not in QUESTIONS["domains"])
            rows.append({"date": r.get("date") or run["date"], "engine": r["engine"], "question": q.get(run.get("lang", "en"), r["q"]), "named": r["named"], "cited": r["cited"], "others": others})
    return rows


PROOF["runs"] = PROOF["runs"] or load_runs()
PQ_TEXT = {
    "en": {"title": "The 40 questions", "lead": "Grouped by buying stage. We ask each one, word for word, in every engine on the list."},
    "fr": {"title": "Les 40 questions", "lead": "Classées par étape d'achat. Nous posons chacune, mot pour mot, à chaque moteur de la liste."},
}


def proof_questions(lang):
    code = lang if lang in ("en", "fr") else "en"
    t = PQ_TEXT[code]
    groups = []
    start = 1
    for st in QUESTIONS["stages"]:
        qs = [q for q in QUESTIONS["questions"] if q["stage"] == st["id"]]
        items = "".join(f"<li>{html.escape(q[code])}</li>" for q in qs)
        groups.append(f'<div class="pq-group"><h4>{st[code]}</h4><ol start="{start}">{items}</ol></div>')
        start += len(qs)
    return f'<details class="deeper pq"><summary>{icon("plus")}{t["title"]}</summary><p>{t["lead"]}</p><div class="pq-grid">{"".join(groups)}</div></details>'
CASES = json.loads((Path(__file__).resolve().parent.parent / "data" / "case-studies.json").read_text(encoding="utf-8"))
PROOF_TEXT = {
    "en": {"date": "Date", "engine": "Engine and surface", "question": "Question", "named": "Named", "cited": "Cited", "others": "Others cited", "yes": "Yes", "no": "No", "none": "Run 1 scheduled. When it is done, every answer lands here: question, engine, date, whether we were named, whether we were cited, and who was cited instead. A run where we are rarely cited will be published as it is.", "caption": "Citation log for echolith.studio", "changes": "Date", "change": "What changed", "case_none": "No case study is published yet. This page is the layout future case studies will use, and it stays out of the sitemap and the navigation until a real one exists.", "challenge": "Challenge", "approach": "Approach", "results": "Results", "quote": "In the client's words", "asof": "Measured"},
    "fr": {"date": "Date", "engine": "Moteur et interface", "question": "Question", "named": "Nommé", "cited": "Cité", "others": "Autres cités", "yes": "Oui", "no": "Non", "none": "Premier relevé programmé. Une fois terminé, chaque réponse arrivera ici : question, moteur, date, si nous sommes nommés, si nous sommes cités, et qui l'est à notre place. Un relevé où nous sommes rarement cités sera publié tel quel.", "caption": "Journal des citations de echolith.studio", "changes": "Date", "change": "Ce qui a changé", "case_none": "Aucune étude de cas n'est encore publiée. Cette page est la mise en page que les futures études de cas utiliseront, et elle reste hors du sitemap et de la navigation tant qu'une vraie étude n'existe pas.", "challenge": "Enjeu", "approach": "Approche", "results": "Résultats", "quote": "Dans les mots du client", "asof": "Mesuré"},
}


PROOF_CHART_TEXT = {
    "en": ("Questions where echolith.studio is cited, by monthly run", "Run 1 scheduled", "The first monthly run of the 40-question test on our own site appears here, with the raw log below it.", "Run", "Real data from the log below. Empty until the first run is logged; nothing here is estimated."),
    "fr": ("Questions où echolith.studio est cité, par passage mensuel", "Premier relevé programmé", "Le premier passage mensuel du test à 40 questions sur notre propre site s'affichera ici, avec le relevé brut en dessous.", "Passage", "Données réelles issues du relevé ci-dessous. Vide jusqu'au premier passage consigné ; rien n'est estimé ici."),
}


def proof_chart(lang):
    t = PROOF_CHART_TEXT[lang]
    runs = PROOF["runs"]
    dates = sorted({r["date"] for r in runs})
    engines = sorted({r["engine"] for r in runs})
    series = [{"name": e, "values": [sum(1 for r in runs if r["date"] == d and r["engine"] == e and r["cited"]) for d in dates]} for e in engines]
    xs = dates or [f"{t[3]} {i}" for i in range(1, 7)]
    fig = {"kind": "line", "tag": "real" if runs else None, "ymax": 40, "title": t[0], "x": xs, "series": series, "empty": t[1], "empty_sub": t[2], "caption": t[4], "accent": 0}
    visuals.figs.DATA["proof-chart"] = fig
    return visuals.render("fig-proof-chart", lang) if "fig-proof-chart" in visuals.REGISTRY else ""


def proof_log(lang):
    t = PROOF_TEXT.get(lang, PROOF_TEXT["en"])
    runs = PROOF["runs"]
    if not runs:
        return f'<div class="glass card"><p>{t["none"]}</p></div>'
    rows = "".join(
        f'<tr><td>{html.escape(r["date"])}</td><td>{html.escape(r["engine"])}</td><td>{html.escape(r["question"])}</td><td>{t["yes"] if r["named"] else t["no"]}</td><td>{t["yes"] if r["cited"] else t["no"]}</td><td>{html.escape(r.get("others", ""))}</td></tr>'
        for r in runs
    )
    return (
        f'<div class="tbl-wrap"><table class="tbl proof-log"><caption class="visually-hidden">{t["caption"]}</caption>'
        f'<thead><tr><th scope="col">{t["date"]}</th><th scope="col">{t["engine"]}</th><th scope="col">{t["question"]}</th><th scope="col">{t["named"]}</th><th scope="col">{t["cited"]}</th><th scope="col">{t["others"]}</th></tr></thead><tbody class="reveal-group">{rows}</tbody></table></div>'
    )


def proof_screens(lang):
    shots = [r for r in PROOF["runs"] if r.get("screenshot")]
    if not shots:
        return ""
    figs = "".join(f'<figure class="glass card" style="margin:0"><img src="{html.escape(r["screenshot"])}" alt="{html.escape(r["engine"] + " , " + r["date"])}" loading="lazy" width="640" height="400"><figcaption class="vx-caption">{html.escape(r["engine"])}, {html.escape(r["date"])}</figcaption></figure>' for r in shots)
    return f'<div class="grid grid-2">{figs}</div>'


def proof_changelog(lang):
    t = PROOF_TEXT.get(lang, PROOF_TEXT["en"])
    code = lang if lang in ("en", "fr") else "en"
    rows = "".join(f'<tr><td>{html.escape(c["date"])}</td><td>{html.escape(c[code])}</td></tr>' for c in sorted(PROOF["changelog"], key=lambda c: c["date"], reverse=True))
    return f'<div class="tbl-wrap"><table class="tbl"><caption class="visually-hidden">Changelog</caption><thead><tr><th scope="col">{t["changes"]}</th><th scope="col">{t["change"]}</th></tr></thead><tbody class="reveal-group">{rows}</tbody></table></div>'


def case_studies(lang):
    t = PROOF_TEXT.get(lang, PROOF_TEXT["en"])
    if not CASES:
        return f'<div class="glass card"><p>{t["case_none"]}</p></div>'
    out = []
    for c in CASES:
        results = "".join(f'<li>{icon("check")}<span><strong>{html.escape(r["metric"])}</strong> {html.escape(r["value"])} <small>{t["asof"]} {html.escape(r["date"])}</small></span></li>' for r in c["results"])
        quote = f'<blockquote class="glass card"><p>{html.escape(c["quote"]["text"])}</p><footer>{html.escape(c["quote"]["by"])}</footer></blockquote>' if c.get("quote") else ""
        out.append(
            f'<article class="glass card"><h2>{html.escape(c["title"])}</h2><h3>{t["challenge"]}</h3><p>{html.escape(c["challenge"])}</p>'
            f'<h3>{t["approach"]}</h3><p>{html.escape(c["approach"])}</p><h3>{t["results"]}</h3><ul class="checklist">{results}</ul>{quote}</article>'
        )
    return "".join(out)


DEMO_TEXT = {
    "en": {
        "eyebrow": "See it run",
        "title": "Watch one source become ten assets",
        "lead": "Pick a sample source and run the pipeline. Everything here is example content, so you can see the stages and the output without sending us anything.",
        "choose": "Choose a sample source",
        "run": "Run the pipeline",
        "replay": "Replay",
        "caption": "Sample run with example content",
        "example": "Example",
        "count": "10 assets from one source, the size of an Etch month. Carve runs 20 to 24 per source.",
        "done": "Run complete. 10 assets ready for review.",
        "assets": "Assets from this source",
        "stages": "Pipeline stages",
        "open": "Open an asset to read an example excerpt",
    },
    "fr": {
        "eyebrow": "Voyez-le tourner",
        "title": "Regardez une source devenir dix contenus",
        "lead": "Choisissez une source d'exemple et lancez la chaîne. Tout ici est du contenu d'exemple : vous voyez les étapes et le résultat sans rien nous envoyer.",
        "choose": "Choisir une source d'exemple",
        "run": "Lancer la chaîne",
        "replay": "Rejouer",
        "caption": "Essai avec du contenu d'exemple",
        "example": "Exemple",
        "count": "10 contenus à partir d'une source, la taille d'un mois Gravure. Taille en produit 20 à 24 par source.",
        "done": "Essai terminé. 10 contenus prêts pour la relecture.",
        "assets": "Contenus issus de cette source",
        "stages": "Étapes de la chaîne",
        "open": "Ouvrez un contenu pour lire un extrait d'exemple",
    },
}


def demo_block(lang):
    if lang not in DEMO_TEXT:
        return ""
    t = DEMO_TEXT[lang]
    first = DEMO["sources"][0]
    chips = "".join(
        f'<label class="demo-chip"><input type="radio" name="demo-source" value="{src["id"]}"{" checked" if i == 0 else ""}><span>{icon(src["icon"])}{html.escape(src[lang]["label"])}</span></label>'
        for i, src in enumerate(DEMO["sources"])
    )
    stages = "".join(
        f'<li class="ds" data-i="{i}"><span class="ds-dot" aria-hidden="true"></span><span class="ds-name">{html.escape(n)}</span><span class="ds-log">{html.escape(first["logs"][lang][i])}</span></li>'
        for i, n in enumerate(DEMO["stages"][lang])
    )
    cards = []
    for k, key in enumerate(DEMO["labels"][lang]):
        n = DEMO["counts"][key]
        badge = f'<span class="dc-n">x{n}</span>' if n > 1 else ""
        mono = " dc-mono" if key == "schema" else ""
        cards.append(
            f'<li><details class="dc"{" open" if k == 0 else ""} data-key="{key}"><summary><span class="dc-name">{html.escape(DEMO["labels"][lang][key])}</span>{badge}</summary>'
            f'<p class="dc-body{mono}">{html.escape(first["cards"][lang][key])}</p></details></li>'
        )
    line_h = '<svg class="demo-line demo-line-h" viewBox="0 0 100 2" preserveAspectRatio="none" aria-hidden="true"><line x1="0" y1="1" x2="100" y2="1" pathLength="1"/></svg>'
    line_v = '<svg class="demo-line demo-line-v" viewBox="0 0 2 100" preserveAspectRatio="none" aria-hidden="true"><line x1="1" y1="0" x2="1" y2="100" pathLength="1"/></svg>'
    return (
        f'<section class="section section-tint" data-ix="demo" data-nav="{"Démo" if lang == "fr" else "Demo"}" aria-labelledby="demo-title"><div class="wrap">'
        f'<div class="section-head"><span class="eyebrow">{t["eyebrow"]}</span><h2 id="demo-title">{t["title"]}</h2><p>{t["lead"]}</p></div>'
        f'<div class="demo glass" data-module="demo" data-lang="{lang}" data-state="done" data-run-label="{t["run"]}" data-replay-label="{t["replay"]}" data-done="{t["done"]}">'
        f'<div class="demo-top"><fieldset class="demo-sources"><legend class="visually-hidden">{t["choose"]}</legend>{chips}</fieldset><span class="demo-tag">{t["example"]}</span></div>'
        f'<div class="demo-src"><strong data-demo-title>{html.escape(first[lang]["title"])}</strong><span data-demo-meta>{html.escape(first[lang]["meta"])}</span><p data-demo-desc>{html.escape(first[lang]["desc"])}</p></div>'
        f'<div class="demo-bar"><button class="btn btn-primary demo-run" type="button" data-demo-run data-cta="demo-run">{t["run"]}</button><p class="demo-caption">{t["caption"]}</p></div>'
        f'<div class="demo-flow" role="group" aria-label="{t["stages"]}">{line_h}{line_v}<ol class="demo-stages">{stages}</ol></div>'
        f'<h3 class="demo-h">{t["assets"]}</h3><ul class="demo-cards" aria-label="{t["open"]}">{"".join(cards)}</ul>'
        f'<p class="demo-count">{t["count"]}</p><p class="visually-hidden" role="status" aria-live="polite" data-demo-status></p>'
        f'</div></div></section>'
    )


CALC_TEXT = {
    "en": {
        "eyebrow": "Your numbers",
        "title": "What would the same output cost in-house?",
        "lead": "Three inputs, your own figures. The tool sizes the plan that matches your video output and prices the same volume of work done by your team. Nothing leaves this page.",
        "videos": "Videos or recordings you publish per month",
        "hours": "Hours your team spends on one finished piece",
        "rate": "Loaded hourly cost of that time",
        "inhouse": "In-house cost for the same volume",
        "ours": "Recommended plan",
        "from": "from",
        "per_month": "per month",
        "basis": "{assets} pieces × {hours} h × {rate}",
        "why_carve": "Carve fits one source a month: the full cluster of 20 to 24 pieces with schema, internal linking and a monthly strategy call. The comparison uses 20 pieces, the low end. Etch is the smaller entry at 10 pieces.",
        "why_monolith": "Monolith is the only plan that processes two or more sources a month, at 28 or more pieces each. The comparison uses 28 pieces per source.",
        "more": "At these inputs your team would spend {diff} less than {plan} a month. The plan earns its price on editing, structure and citation checks, not on hours.",
        "less": "At these inputs {plan} costs {diff} less a month than your team's time for the same volume.",
        "note": "Your inputs, not a quote. It compares budgets for the same number of pieces, not identical work: recruiting, tools and management time are not counted.",
        "book": "Book a strategy call",
        "plan_msg": "Plan from the calculator",
    },
    "fr": {
        "eyebrow": "Vos chiffres",
        "title": "Que coûterait la même production en interne ?",
        "lead": "Trois données, vos propres chiffres. L'outil choisit l'offre qui correspond à votre rythme de vidéos et chiffre le même volume produit par votre équipe. Rien ne quitte cette page.",
        "videos": "Vidéos ou enregistrements publiés par mois",
        "hours": "Heures de votre équipe pour un contenu fini",
        "rate": "Coût horaire chargé de ce temps",
        "inhouse": "Coût interne pour le même volume",
        "ours": "Offre recommandée",
        "from": "dès",
        "per_month": "par mois",
        "basis": "{assets} contenus × {hours} h × {rate}",
        "why_carve": "Taille convient à une source par mois : le cluster complet de 20 à 24 contenus, avec schema, maillage interne et un appel stratégique mensuel. La comparaison retient 20 contenus, le bas de la fourchette. Gravure est l'entrée plus légère, à 10 contenus.",
        "why_monolith": "Monolithe est la seule offre qui traite deux sources ou plus par mois, à 28 contenus ou plus chacune. La comparaison retient 28 contenus par source.",
        "more": "Avec ces données, votre équipe dépenserait {diff} de moins que {plan} par mois. L'offre se justifie par la relecture, la structure et le contrôle des citations, pas par les heures.",
        "less": "Avec ces données, {plan} coûte {diff} de moins par mois que le temps de votre équipe pour le même volume.",
        "note": "Vos données, pas un devis. On compare des budgets pour un même nombre de contenus, pas un travail identique : recrutement, outils et temps de management ne sont pas comptés.",
        "book": "Réserver un appel stratégique",
        "plan_msg": "Offre issue du calculateur",
    },
}
CALC_DEFAULTS = {"videos": 1, "hours": 4, "rate": 60}
TIER_NAMES = {"en": {"etch": "Etch", "carve": "Carve", "monolith": "Monolith"}, "fr": {"etch": "Gravure", "carve": "Taille", "monolith": "Monolithe"}}
TIER_PRICES = {"etch": 2500, "carve": 5500, "monolith": 12000}


def calc_money(lang, n):
    digits = f"{int(n):,}"
    if lang == "fr":
        return digits.replace(",", "\u202f") + "\u00a0€"
    return "€" + digits


def calc_result(videos, hours, rate):
    tier = "monolith" if videos >= 2 else "carve"
    assets = 28 * videos if tier == "monolith" else 20
    return tier, assets, assets * hours * rate


def calc_block(lang):
    if lang not in CALC_TEXT:
        return ""
    t = CALC_TEXT[lang]
    d = CALC_DEFAULTS
    tier, assets, inhouse = calc_result(d["videos"], d["hours"], d["rate"])
    name = TIER_NAMES[lang][tier]
    price = TIER_PRICES[tier]
    m = lambda n: calc_money(lang, n)
    diff = abs(inhouse - price)
    verdict = (t["more"] if inhouse < price else t["less"]).format(plan=name, diff=m(diff))
    notes = urllib.parse.quote(f'{t["plan_msg"]}: {name}')
    i18n = {k: t[k] for k in ("basis", "why_carve", "why_monolith", "more", "less")}
    i18n["names"] = TIER_NAMES[lang]
    return (
        f'<section class="section" data-ix="calc" aria-labelledby="calc2-title"><div class="wrap">'
        f'<div class="section-head"><span class="eyebrow">{t["eyebrow"]}</span><h2 id="calc2-title">{t["title"]}</h2><p>{t["lead"]}</p></div>'
        f'<div class="calc2" data-module="calc" data-lang="{lang}" data-plan-msg="{t["plan_msg"]}" data-i18n="{html.escape(json.dumps(i18n, ensure_ascii=False))}">'
        f'<form class="calc2-form" action="#calc2-title">'
        f'<div class="cf"><label for="cx-videos">{t["videos"]}</label><output for="cx-videos" data-out="videos">{d["videos"]}</output><input id="cx-videos" type="range" min="1" max="6" step="1" value="{d["videos"]}" data-key="videos"></div>'
        f'<div class="cf"><label for="cx-hours">{t["hours"]}</label><output for="cx-hours" data-out="hours">{d["hours"]}</output><input id="cx-hours" type="range" min="1" max="16" step="1" value="{d["hours"]}" data-key="hours"></div>'
        f'<div class="cf"><label for="cx-rate">{t["rate"]}</label><output for="cx-rate" data-out="rate">{m(d["rate"])}</output><input id="cx-rate" type="range" min="20" max="200" step="5" value="{d["rate"]}" data-key="rate"></div>'
        f'</form>'
        f'<div class="calc2-out" aria-live="polite" aria-atomic="true">'
        f'<div class="co-grid"><div class="co-col"><h3>{t["inhouse"]}</h3><p class="co-big" data-current>{m(inhouse)}</p><p class="co-sub" data-basis>{t["basis"].format(assets=assets, hours=d["hours"], rate=m(d["rate"]))}</p></div>'
        f'<div class="co-col co-ours"><h3>{t["ours"]}</h3><p class="co-big"><span class="co-from" data-from-label{"" if tier == "monolith" else " hidden"}>{t["from"]} </span><span data-plan-price>{m(price)}</span></p><p class="co-sub"><strong data-plan-name>{name}</strong> {t["per_month"]}</p></div></div>'
        f'<p class="co-why" data-why>{t["why_" + tier]}</p>'
        f'<p class="co-verdict" data-verdict>{verdict}</p>'
        f'<p class="co-note">{t["note"]}</p>'
        f'<a class="btn btn-primary" href="{CAL_URL}?lng={lang}&notes={notes}" {BOOK_ATTRS} data-cta="calc" data-calc-book>{t["book"]}{icon("arrow", "flip")}</a>'
        f'</div></div></div></section>'
    )


TEASER = json.loads((DATA_DIR / "citation-teaser.json").read_text(encoding="utf-8"))
TEASER_TEXT = {
    "en": {
        "eyebrow": "Citation teaser",
        "title": "Ask the question your buyer asks",
        "lead": "Pick a question a buyer in your market would type into an AI assistant. See what kinds of sources an answer draws on, and who tends to get cited.",
        "label": "Pick a buyer question",
        "placeholder": "Choose a question",
        "you": "Buyer",
        "assistant": "AI answer, summarized",
        "sources": "Sources it draws on",
        "checked": "Checked on {date} in {engine}. Sources are described by type, not by brand.",
        "skip": "Show the full answer",
        "industries": {"b2b-saas": "B2B software", "e-commerce": "E-commerce", "agencies": "Agencies", "local-services": "Local services"},
        "form_title": "Get this run for your own brand",
        "form_text": "Send your site and we run one buyer question for your market and send back who gets cited. Free, in 3 business days.",
        "email": "Work email",
        "site": "Website",
        "send": "Send me my run",
        "err": "That did not send. Check your connection and try again.",
        "audit": "Need all 40 questions, faster? See the AI Citation Audit, 490 euros, 5 business days.",
    },
    "fr": {
        "eyebrow": "Aperçu des citations",
        "title": "Posez la question que pose votre acheteur",
        "lead": "Choisissez une question qu'un acheteur de votre marché taperait dans un assistant IA. Voyez sur quels types de sources s'appuie une réponse, et qui tend à être cité.",
        "label": "Choisir une question d'acheteur",
        "placeholder": "Choisir une question",
        "you": "Acheteur",
        "assistant": "Réponse d'IA, résumée",
        "sources": "Sources sur lesquelles elle s'appuie",
        "checked": "Vérifié le {date} dans {engine}. Les sources sont décrites par type, pas par marque.",
        "skip": "Afficher la réponse complète",
        "industries": {"b2b-saas": "Logiciels B2B", "e-commerce": "E-commerce", "agencies": "Agences", "local-services": "Services locaux"},
        "form_title": "Obtenez cet essai pour votre marque",
        "form_text": "Envoyez votre site : nous lançons une question d'acheteur pour votre marché et nous vous renvoyons qui est cité. Gratuit, sous 3 jours ouvrés.",
        "email": "E-mail professionnel",
        "site": "Site web",
        "send": "Recevoir mon essai",
        "err": "L'envoi a échoué. Vérifiez votre connexion et réessayez.",
        "audit": "Besoin des 40 questions, plus vite ? Voir l'audit de citations IA, 490 euros, 5 jours ouvrés.",
    },
}


def teaser_block(lang, pid):
    if not SITE.get("citationTeaser") or lang not in TEASER_TEXT:
        return ""
    entries = [e for e in TEASER["entries"] if e["lang"] == lang]
    unverified = [e["qid"] for e in entries if not e.get("verified") or not e.get("dateChecked") or not e.get("engine")]
    if unverified:
        raise SystemExit("citationTeaser is on but these entries are not verified: " + ", ".join(unverified))
    t = TEASER_TEXT[lang]
    groups = {}
    for e in entries:
        groups.setdefault(e["industry"], []).append(e)
    options = "".join(
        f'<optgroup label="{html.escape(t["industries"][ind])}">' + "".join(f'<option value="{e["qid"]}">{html.escape(e["question"])}</option>' for e in items) + "</optgroup>"
        for ind, items in groups.items()
    )
    static = "".join(
        f'<div class="tz-item"><dt>{html.escape(e["question"])}</dt><dd><strong>{t["sources"]}:</strong> {html.escape(", ".join(e["citedTypes"]))}. {html.escape(e["summary"])}</dd></div>'
        for e in entries
    )
    payload = json.dumps({"entries": entries, "punchline": TEASER["punchline"][lang], "text": {k: t[k] for k in ("you", "assistant", "sources", "checked", "skip")}}, ensure_ascii=False).replace("</", "<\\/")
    NL_COUNTER[0] += 1
    fid = f"tz-{NL_COUNTER[0]}"
    audit = f'<a class="text-link" href="{url(lang, "audit")}" data-cta="teaser-audit">{t["audit"]}</a>' if exists(lang, "audit") else ""
    return (
        f'<section class="section" data-ix="teaser" aria-labelledby="tz-title"><div class="wrap">'
        f'<div class="section-head"><span class="eyebrow">{t["eyebrow"]}</span><h2 id="tz-title">{t["title"]}</h2><p>{t["lead"]}</p></div>'
        f'<div class="tz glass" data-module="teaser" data-lang="{lang}"><script type="application/json" data-tz-data>{payload}</script>'
        f'<div class="tz-ui"><label class="tz-label" for="tz-q">{t["label"]}</label><select id="tz-q" data-tz-select><option value="">{t["placeholder"]}</option>{options}</select>'
        f'<div class="tz-pane" data-tz-pane aria-live="polite"></div></div>'
        f'<dl class="tz-static">{static}</dl>'
        f'<form class="tz-form pageclip-form" action="{LEADS_ACTION}" method="post" data-lead-form data-form-name="teaser" data-track-form="teaser">{lead_fields("teaser", lang, pid)}'
        f'<h3>{t["form_title"]}</h3><p>{t["form_text"]}</p>'
        f'<div class="nl-row"><label class="visually-hidden" for="{fid}-e">{t["email"]}</label><input id="{fid}-e" type="email" name="email" required autocomplete="email" placeholder="{t["email"]}">'
        f'<label class="visually-hidden" for="{fid}-w">{t["site"]}</label><input id="{fid}-w" type="url" name="website" required inputmode="url" placeholder="{t["site"]} (https://)">'
        f'<button class="btn btn-primary pageclip-form__submit" type="submit" data-cta="teaser-lead">{t["send"]}</button></div>'
        f'<p class="nl-status" data-form-ok hidden role="status"></p><p class="nl-status is-error" data-form-error hidden role="alert" data-msg="{t["err"]}"></p></form>'
        f'<p class="tz-audit">{audit}</p></div></div></section>'
    )


NL_COUNTER = [0]


def lead_fields(form_name, lang, pid):
    return (
        f'<input type="hidden" name="form" value="{form_name}"><input type="hidden" name="source" value="{pid}"><input type="hidden" name="language" value="{lang}">'
        '<input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">'
    )


def newsletter_form(lang, pid, place):
    t = UI[lang]
    NL_COUNTER[0] += 1
    fid = f"nl-{NL_COUNTER[0]}"
    return (
        f'<form class="nl-form pageclip-form" action="{LEADS_ACTION}" method="post" data-lead-form data-form-name="newsletter" data-track-form="newsletter">'
        f'{lead_fields("newsletter", lang, pid)}'
        f'<label class="visually-hidden" for="{fid}">{t["nl_label"]}</label>'
        f'<div class="nl-row"><input id="{fid}" type="email" name="email" required autocomplete="email" inputmode="email" placeholder="{t["nl_label"]}">'
        f'<button class="btn btn-ghost pageclip-form__submit" type="submit" data-cta="newsletter-{place}">{t["nl_btn"]}</button></div>'
        f'<p class="nl-status" data-form-ok hidden role="status" data-msg="{t["nl_ok"]}"></p>'
        f'<p class="nl-status is-error" data-form-error hidden role="alert" data-msg="{t["nl_err"]}"></p>'
        '</form>'
    )


def newsletter_block(lang, pid, place):
    t = UI[lang]
    inner = f'<div class="nl-copy"><h2 id="nl-title-{place}">{t["nl_title"]}</h2><p>{t["nl_text"]}</p></div>{newsletter_form(lang, pid, place)}'
    if place == "footer":
        return f'<div class="nl-block glass">{inner}</div>'
    return f'<section class="nl-block glass" aria-labelledby="nl-title-{place}">{inner}</section>'


AUDIT_FORM = {
    "en": {"name": "Name", "company": "Company", "site": "Website or content link", "email": "Work email", "send": "Request the audit", "note": "Payment is taken after a short fit check, not before.", "ok": "Request received.", "err": "That did not send. Check your connection and try again.", "pay": "Pay and start the audit"},
    "fr": {"name": "Nom", "company": "Entreprise", "site": "Site ou lien de contenu", "email": "E-mail professionnel", "send": "Demander l'audit", "note": "Le paiement intervient après un court échange pour vérifier l'adéquation, pas avant.", "ok": "Demande reçue.", "err": "L'envoi a échoué. Vérifiez votre connexion et réessayez.", "pay": "Payer et lancer l'audit"},
}


def audit_request(lang):
    f = AUDIT_FORM.get(lang, AUDIT_FORM["en"])
    if SITE["stripeAuditUrl"]:
        return f'<div class="audit-pay"><a class="btn btn-primary" href="{SITE["stripeAuditUrl"]}" rel="noopener" data-cta="audit-pay" data-audit-pay>{f["pay"]}{icon("arrow", "flip")}</a><p class="form-note">{UI.get(lang, UI["en"]).get("audit_note", UI["en"]["audit_note"])}</p></div>'
    return (
        f'<form class="form pageclip-form" action="{CONTACT_ACTION}" method="post" data-lead-form data-form-name="audit" data-track-form="audit" data-thanks="{url(lang, "thanks-audit")}">'
        f'{lead_fields("audit", lang, "audit")}'
        f'<div class="form-row"><div class="field"><label for="a-name">{f["name"]}</label><input id="a-name" name="name" type="text" required autocomplete="name"></div>'
        f'<div class="field"><label for="a-company">{f["company"]}</label><input id="a-company" name="company" type="text" required autocomplete="organization"></div></div>'
        f'<div class="form-row"><div class="field"><label for="a-site">{f["site"]}</label><input id="a-site" name="website" type="url" required inputmode="url" placeholder="https://"></div>'
        f'<div class="field"><label for="a-email">{f["email"]}</label><input id="a-email" name="email" type="email" required autocomplete="email"></div></div>'
        f'<button class="btn btn-primary pageclip-form__submit" type="submit" data-cta="audit-request">{f["send"]}{icon("arrow", "flip")}</button>'
        f'<p class="form-note">{f["note"]} {UI.get(lang, UI["en"]).get("audit_note", UI["en"]["audit_note"])}</p>'
        f'<p class="form-status is-error" data-form-error hidden role="alert" data-msg="{f["err"]}"></p></form>'
    )


def tag_ctas(page, pid):
    counter = [0]
    medium = pid.replace("/", "-")

    def one(m):
        attrs = m.group(1)
        is_cal = f'href="{CAL_URL}' in attrs
        is_btn = bool(re.search(r'class="[^"]*\bbtn\b', attrs))
        if not (is_cal or is_btn):
            return m.group(0)
        track = re.search(r'data-track="([^"]+)"', attrs)
        existing = re.search(r'data-cta="([^"]+)"', attrs)
        if existing:
            cta = existing.group(1)
        else:
            counter[0] += 1
            cta = track.group(1) if track else f"{medium}-cta{counter[0]}"
            attrs += f' data-cta="{cta}"'
        if is_cal and "utm_source" not in attrs:
            attrs = re.sub(r'href="(' + re.escape(CAL_URL) + r'[^"]*)"', lambda h: f'href="{h.group(1)}&amp;utm_source=site&amp;utm_medium={medium}&amp;utm_campaign={cta}"' if "?" in h.group(1) else f'href="{h.group(1)}?utm_source=site&amp;utm_medium={medium}&amp;utm_campaign={cta}"', attrs, count=1)
        return f"<a{attrs}>"

    return re.sub(r"<a\b([^>]*)>", one, page)


def article_cta(lang, pid, body):
    if not pid.startswith("blog/"):
        return body
    slug = pid.split("/", 1)[1]
    t = UI[lang]
    audit = slug in AUDIT_POSTS and exists(lang, "audit")
    if '<div id="cta">' not in body:
        if audit:
            block = f'<div id="cta"><p>{t["post_kicker"]}</p><h2>{t["post_audit_title"]}</h2><p>{t["post_audit_text"]}</p><a href="@audit" data-cta="post-audit">{t["audit_cta"]}</a><p class="cta-second"><a class="text-link" href="@@book" data-cta="post-book">{t["book"]}</a></p></div>'
        else:
            block = f'<div id="cta"><p>{t["post_kicker"]}</p><h2>{t["post_call_title"]}</h2><p>{t["post_call_text"]}</p><a href="@@book" data-cta="post-book">{t["book"]}</a></div>'
        return body.rstrip() + "\n" + block
    contact = r'<a href="@contact">[^<]*</a>'
    if audit:
        replacement = f'<a href="@audit" data-cta="post-audit">{t["audit_cta"]}</a><a href="@@book" data-cta="post-book">{t["book"]}</a>'
    else:
        replacement = f'<a href="@@book" data-cta="post-book">{t["book"]}</a>'
    return re.sub(contact, replacement, body, count=1)


AUDIT_POSTS = {"the-anatomy-of-a-cited-page", "geo-for-francophone-markets", "content-decay-in-ai-answers", "b2b-buyer-questions-map", "llms-txt-what-to-do", "schema-markup-ai-engines-read", "measure-ai-citations", "get-cited-by-chatgpt-perplexity-gemini", "webinar-to-content-system", "content-audit-ai-retrieval", "answer-engine-visibility-guide", "entity-seo-for-founders", "repurposing-mistakes-that-kill-authority", "geo-in-french-and-arabic"}


def cta_band(lang, invert=False, has_audit=False):
    t = UI[lang]
    second = f'<a class="btn btn-ghost" href="{url(lang, "audit")}" data-track="band-audit">{t["band_audit"]}</a>' if exists(lang, "audit") and not has_audit else (f'<a class="btn btn-ghost" href="{url(lang, "pricing")}" data-track="band-pricing">{t["see_pricing"]}</a>' if exists(lang, "pricing") else "")
    return f'''<section class="cta-band{" band-invert" if invert else ""}" aria-labelledby="cta-band-title">
<div class="wrap">
{pic(lang, "rotunda-pool", "21x9", "(max-width: 1100px) 92vw, 1040px", "im-cta", deco=True)}
<span class="eyebrow">{t["cta_kicker"]}</span>
<h2 id="cta-band-title">{t["cta_title"]}</h2>
<p>{t["cta_text"]}</p>
{ladder_short(lang)}
<div class="hero-actions"><a class="btn btn-primary" href="{book_href(lang)}" {BOOK_ATTRS} data-track="band-book">{t["band_book"]}{icon("arrow", "flip")}</a>{second}</div>
<p class="book-note">{t["book_note"]}</p>
<p class="hero-note">{t["cta_terms"]}</p>
</div>
</section>'''

STACK_TEXT = {
    "en": {"eyebrow": "The stack", "title": "The tools that run the work", "text": "These are the tools behind the pipeline, the booking, the lead forms and the measurement on this site."},
    "fr": {"eyebrow": "La pile technique", "title": "Les outils qui font tourner le travail", "text": "Ce sont les outils derrière le pipeline, la prise de rendez-vous, les formulaires et la mesure sur ce site."},
}
LAB_TEXT = {
    "en": {"eyebrow": "Lab notes", "title": "What we published lately", "all": "All articles", "teardown": "Teardown", "article": "Article"},
    "fr": {"eyebrow": "Carnet du labo", "title": "Nos dernières publications", "all": "Tous les articles", "teardown": "Analyse", "article": "Article"},
}


def labnotes_block(lang):
    t = LAB_TEXT["fr" if lang == "fr" else "en"]
    lt = LIST_TEXT[lang]
    items = []
    for hub in ("blog", "teardowns"):
        if exists(lang, hub):
            for pid, meta, body in children(lang, hub):
                if meta.get("date"):
                    items.append((meta["date"], pid, meta, body))
    items.sort(key=lambda x: x[0], reverse=True)
    cards = "".join(
        f'<a class="glass card list-card" href="{url(lang, pid)}"><p class="card-meta">{t["teardown"] if pid.startswith("teardowns/") else t["article"]} · {human_date(lang, date)}</p>'
        f'<h3>{strip_tags(meta.get("h1", meta["title"]))}</h3><p>{meta.get("summary", meta["description"])}</p><span class="card-link">{lt["read"]}{icon("arrow")}</span></a>'
        for date, pid, meta, body in items[:3]
    )
    if not cards:
        return ""
    return (
        f'<section class="section" data-nav="{"Carnet" if lang == "fr" else "Lab notes"}" aria-labelledby="labnotes-title"><div class="wrap">'
        f'<div class="section-head"><span class="eyebrow">{t["eyebrow"]}</span><h2 id="labnotes-title">{t["title"]}</h2></div>'
        f'<div class="labnotes reveal-group">{cards}</div>'
        f'<p style="margin-top:22px"><a class="text-link" href="{url(lang, "blog")}">{t["all"]}</a></p></div></section>'
    )

GLOSS_EXTRA = json.loads((DATA_DIR / "glossary-extra.json").read_text(encoding="utf-8"))
GLOSS_TABLE = json.loads((DATA_DIR / "glossary-table.json").read_text(encoding="utf-8"))
GT_TEXT = {"en": ("Term", "Means", "Example", "Why AI cares", "The term at a glance"), "fr": ("Terme", "Signifie", "Exemple", "Pourquoi l'IA y tient", "Le terme en bref")}


def gloss_table(lang, pid, meta):
    slug = pid.split("/", 1)[1]
    ex = GLOSS_TABLE.get(slug, {}).get(lang)
    why = GLOSS_EXTRA.get(slug, {}).get(lang)
    if not ex or not why:
        return ""
    t = GT_TEXT[lang]
    term = strip_tags(meta.get("h1", meta["title"]))
    means = meta.get("summary", meta["description"])
    return (
        f'<div class="table-wrap gl-table"><table><caption>{t[4]}</caption><thead><tr><th scope="col">{t[0]}</th><th scope="col">{t[1]}</th><th scope="col">{t[2]}</th><th scope="col">{t[3]}</th></tr></thead>'
        f"<tbody><tr><td>{html.escape(term)}</td><td>{html.escape(means)}</td><td>{html.escape(ex)}</td><td>{html.escape(why)}</td></tr></tbody></table></div>\n"
    )
TAXONOMY = json.loads((DATA_DIR / "taxonomy.json").read_text(encoding="utf-8"))
SOURCE_MIX = json.loads((DATA_DIR / "source-mix.json").read_text(encoding="utf-8"))

BX_TEXT = {
    "en": {"cats": "Categories", "all": "All", "search": "Search the articles", "ph": "Type a word or a question", "none": "No article matches that search.", "count": "{n} articles", "new": "New", "updated": "Updated", "featured": "Latest", "found": "{n} found"},
    "fr": {"cats": "Catégories", "all": "Tous", "search": "Rechercher dans les articles", "ph": "Tapez un mot ou une question", "none": "Aucun article ne correspond à cette recherche.", "count": "{n} articles", "new": "Nouveau", "updated": "Mis à jour", "featured": "Dernier article", "found": "{n} trouvés"},
}


def days_since(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return (datetime.date.today() - datetime.date(y, m, d)).days


def post_badge(lang, meta):
    t = BX_TEXT[lang]
    stamp = meta.get("modified", meta.get("date", ""))
    if not stamp:
        return ""
    if days_since(meta.get("date", stamp)) <= 14:
        return f'<span class="bx-badge is-new">{t["new"]}</span>'
    return f'<span class="bx-badge">{t["updated"]} {human_date(lang, stamp)}</span>'


def blog_posts(lang):
    return [(pid, meta, body) for pid, meta, body in children(lang, "blog")]


def blog_index(lang):
    code = lang if lang in ("en", "fr") else "en"
    t, lt = BX_TEXT[code], LIST_TEXT[lang]
    posts = blog_posts(lang)
    if not posts:
        return ""
    cats = TAXONOMY["categories"]

    def card(pid, meta, body, feature=False, cover=None):
        slug = pid.split("/", 1)[1]
        cat = TAXONOMY["posts"].get(slug, "systems")
        title = strip_tags(meta.get("h1", meta["title"]))
        summary = meta.get("summary", meta["description"])
        hay = html.escape((title + " " + summary).lower(), quote=True)
        cls = "glass card list-card bx-card" + (" bx-feature" if feature else "")
        kicker = f'<span class="kicker">{cats[cat][code]} · {t["featured"]}</span>' if feature else ""
        badge = f' <span class="bx-badge is-new">{t["new"]}</span>' if days_since(meta["date"]) <= 14 else ""
        return (
            f'<a class="{cls}" href="{url(lang, pid)}" data-cat="{cat}" data-hay="{hay}">'
            f'<div class="card-cover"{"" if cover else " data-anim"}>{cover or art.cover_svg(pid)}</div>'
            f'{kicker}<h3>{title}</h3><p>{summary}</p>'
            f'<p class="card-meta">{card_date(lang, meta["date"])} · <span>{reading_time(body)} min</span>{badge}</p>'
            f'<span class="card-link">{lt["read"]}{icon("arrow")}</span></a>'
        )

    first = posts[0]
    fattrs, ftag, fbtn, _, _ = video_parts(code, film_name(code, "film-lantern"), "cover")
    chips = "".join(
        f'<a class="bx-chip" href="#cat-{cid}" data-cat="{cid}">{c[code]} <span>{sum(1 for p in posts if TAXONOMY["posts"].get(p[0].split("/", 1)[1], "systems") == cid)}</span></a>'
        for cid, c in cats.items()
    )
    sections = []
    for cid, c in cats.items():
        items = [p for p in posts if p is not first and TAXONOMY["posts"].get(p[0].split("/", 1)[1], "systems") == cid]
        first_in = TAXONOMY["posts"].get(first[0].split("/", 1)[1], "systems") == cid
        if not items and not first_in:
            continue
        sections.append(f'<section class="bx-cat" id="cat-{cid}" data-cat="{cid}" aria-labelledby="cat-{cid}-t"><h2 id="cat-{cid}-t" class="bx-h">{c[code]}</h2><div class="grid grid-3">{"".join(card(*p) for p in items)}</div></section>')
    i18n = html.escape(json.dumps({"all": t["all"], "none": t["none"], "found": t["found"]}, ensure_ascii=False))
    return (
        f'<div class="bx" data-ix="bx" data-module="blogidx" data-index="/assets/data/blog-index-{code}.json" data-i18n="{i18n}">'
        f'<div class="bx-tools"><nav class="bx-chips" aria-label="{t["cats"]}">{chips}</nav>'
        f'<div class="bx-search"><label for="bx-q">{t["search"]}</label><input id="bx-q" type="search" autocomplete="off" placeholder="{t["ph"]}"></div></div>'
        f'<p class="bx-status" role="status" aria-live="polite"></p>'
        f'<div class="bx-featured reveal vid-cover" {fattrs}>{card(*first, feature=True, cover=ftag)}{fbtn}</div>'
        f'{"".join(sections)}<p class="bx-none" hidden>{t["none"]}</p></div>'
    )


def blog_index_json(lang):
    code = lang if lang in ("en", "fr") else "en"
    rows = []
    for pid, meta, body in blog_posts(lang):
        slug = pid.split("/", 1)[1]
        rows.append({"u": url(lang, pid), "t": strip_tags(meta.get("h1", meta["title"])), "d": strip_tags(meta.get("summary", meta["description"])), "c": TAXONOMY["posts"].get(slug, "systems")})
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"))


GL_TEXT = {
    "en": {"rail": "Jump to a letter", "why": "Why it matters for citations", "flip": "Show why it matters for citations", "back": "Back to the definition", "related": "How the terms connect", "map": "Terms linked to"},
    "fr": {"rail": "Aller à une lettre", "why": "Pourquoi cela compte pour les citations", "flip": "Voir pourquoi cela compte pour les citations", "back": "Revenir à la définition", "related": "Comment les termes s'articulent", "map": "Termes liés à"},
}


def first_letter(title):
    plain = unicodedata.normalize("NFD", strip_tags(title)).strip()
    for ch in plain:
        if ch.isalpha():
            return ch.upper()
    return "#"


def gloss_terms(lang):
    return sorted(children(lang, "glossary"), key=lambda x: unicodedata.normalize("NFD", strip_tags(x[1].get("h1", x[1]["title"]))).lower())


def glossary_index(lang):
    if lang not in GL_TEXT:
        return ""
    t = GL_TEXT[lang]
    terms = gloss_terms(lang)
    groups = {}
    for pid, meta, body in terms:
        title = strip_tags(meta.get("h1", meta["title"]))
        groups.setdefault(first_letter(title), []).append((pid, meta, title))
    rail = "".join(f'<a href="#letter-{l}" data-letter="{l}">{l}</a>' for l in groups)
    sections = []
    for letter, items in groups.items():
        cards = []
        for pid, meta, title in items:
            slug = pid.split("/", 1)[1]
            why = GLOSS_EXTRA.get(slug, {}).get(lang, "")
            summary = meta.get("summary", meta["description"])
            back = f'<p>{why}</p>' if why else ""
            cards.append(
                f'<article class="glass card gt"><div class="gt-faces"><div class="gt-face gt-front"><h3><a href="{url(lang, pid)}">{title}</a></h3><p>{summary}</p></div>'
                f'<div class="gt-face gt-back">{back}<a class="card-link" href="{url(lang, pid)}">{LIST_TEXT[lang]["read"]}{icon("arrow")}</a></div></div></article>'
            )
        sections.append(f'<section class="gl-letter" id="letter-{letter}" data-letter="{letter}" aria-labelledby="letter-{letter}-t"><h2 id="letter-{letter}-t" class="gl-l">{letter}</h2><div class="grid grid-3 glossary-grid">{"".join(cards)}</div></section>')
    i18n = html.escape(json.dumps({"flip": t["flip"], "back": t["back"]}, ensure_ascii=False))
    return f'<div class="gl" data-ix="gl" data-module="glossary" data-i18n="{i18n}"><nav class="gl-rail" aria-label="{t["rail"]}">{rail}</nav><div class="gl-body">{"".join(sections)}</div></div>'


MIX_TEXT = {
    "en": {"title": "Pick the source you have", "lead": "The same pipeline reads each source differently. Here is what we pull out of each one.", "label": "Source type"},
    "fr": {"title": "Choisissez la source que vous avez", "lead": "La même chaîne de production lit chaque source différemment. Voici ce que nous tirons de chacune.", "label": "Type de source"},
}
MIX_MORE = {"en": {"blog": "How a blog post becomes pages", "video": "How a YouTube video becomes pages", "podcast": "How a podcast becomes pages", "webinar": "How a webinar becomes pages"}, "fr": {"blog": "Comment un article devient des pages", "video": "Comment une vidéo devient des pages", "podcast": "Comment un podcast devient des pages", "webinar": "Comment un webinaire devient des pages"}}
MIX_LABEL = {"en": {"blog": "Blog post", "video": "YouTube video", "podcast": "Podcast", "webinar": "Webinar"}, "fr": {"blog": "Article de blog", "video": "Vidéo YouTube", "podcast": "Podcast", "webinar": "Webinaire"}}


def mix_block(lang):
    if lang not in MIX_TEXT:
        return ""
    t = MIX_TEXT[lang]
    rows = []
    for s in SOURCE_MIX["sources"]:
        sid = s["id"]
        d = s[lang]
        pulls = "".join(f"<li>{html.escape(html.unescape(x))}</li>" for x in d["pull"])
        more = f'<a class="text-link" href="{url(lang, s["page"])}">{MIX_MORE[lang][sid]}</a>' if exists(lang, s["page"]) else ""
        rows.append(f'<div class="mix-row"><dt>{MIX_LABEL[lang][sid]}</dt><dd><ul>{pulls}</ul>{more}</dd></div>')
    return (
        f'<section class="section" aria-labelledby="mix-title"><div class="wrap"><div class="section-head"><span class="eyebrow">{t["label"]}</span><h2 id="mix-title">{t["title"]}</h2><p>{t["lead"]}</p></div>'
        f'<dl class="mix-list">{"".join(rows)}</dl></div></section>'
    )


def post_nav(lang, pid):
    if not pid.startswith("blog/") or lang not in ("en", "fr"):
        return ""
    posts = blog_posts(lang)
    ids = [p[0] for p in posts]
    if pid not in ids:
        return ""
    i = ids.index(pid)
    t = {"en": ("Newer", "Older"), "fr": ("Plus récent", "Plus ancien")}[lang]

    def tile(p, label, cls):
        slug = p[0].split("/", 1)[1]
        return f'<a class="pn {cls}" href="{url(lang, p[0])}"><span class="pn-cover" aria-hidden="true">{art.cover_svg(p[0])}</span><span class="pn-t"><span class="kicker">{label}</span><strong>{strip_tags(p[1].get("h1", p[1]["title"]))}</strong></span></a>'

    newer = tile(posts[i - 1], t[0], "pn-prev") if i > 0 else ""
    older = tile(posts[i + 1], t[1], "pn-next") if i + 1 < len(posts) else ""
    if not (newer or older):
        return ""
    return f'<nav class="post-nav" aria-label="{t[0]} / {t[1]}">{newer}{older}</nav>'



LADDER_TEXT = {
    "en": {
        "eyebrow": "The ladder", "title": "Three steps, from a free call to a monthly plan", "lead": "Start where the risk is lowest. Each step answers a bigger question than the one before.",
        "steps": [
            ("01", "Free", "Strategy call", "30 minutes. We test 3 of your buyers' questions live in the AI engines and tell you what we see.", "Book a strategy call", "book"),
            ("02", "€490", "AI Citation Audit", "40 questions, {{engines-n}} engines, a written report and a 90-day plan. Credited against your first month.", "See the audit", "audit"),
            ("03", "From €2,500 a month", "Plans", "The system running monthly: Etch, Carve or Monolith, with a citation check in every plan.", "Compare the plans", "plans"),
        ],
        "short": ["Free strategy call: 3 questions tested live", "AI Citation Audit, €490: 40 questions and a report", "Plans: the system running monthly"],
    },
    "fr": {
        "eyebrow": "L'échelle", "title": "Trois étapes, d'un appel gratuit à une offre mensuelle", "lead": "Commencez là où le risque est le plus faible. Chaque étape répond à une question plus grande que la précédente.",
        "steps": [
            ("01", "Gratuit", "Appel stratégique", "30 minutes. Nous testons en direct 3 des questions de vos acheteurs dans les moteurs d'IA et vous disons ce que nous voyons.", "Réserver un appel stratégique", "book"),
            ("02", "490 €", "Audit de citations IA", "40 questions, {{engines-n}} moteurs, un rapport écrit et un plan sur 90 jours. Déduit de votre premier mois.", "Voir l'audit", "audit"),
            ("03", "À partir de 2 500 € par mois", "Offres", "Le système qui tourne chaque mois : Gravure, Taille ou Monolithe, avec un contrôle des citations dans chaque offre.", "Comparer les offres", "plans"),
        ],
        "short": ["Appel stratégique gratuit : 3 questions testées en direct", "Audit de citations IA, 490 € : 40 questions et un rapport", "Offres : le système qui tourne chaque mois"],
    },
}


def ladder_block(lang):
    code = lang if lang in LADDER_TEXT else "en"
    t = LADDER_TEXT[code]
    links = {"book": book_href(lang), "audit": url(lang, "audit") if exists(lang, "audit") else book_href(lang), "plans": url(lang, "pricing") + "#plans"}
    cards = []
    for n, price, name, text, cta, key in t["steps"]:
        attrs = f' {BOOK_ATTRS}' if key == "book" else ""
        cards.append(
            f'<li class="ld-step"><span class="ld-price">{price}</span><h3>{name}</h3><p>{text}</p>'
            f'<a class="ld-link" href="{links[key]}"{attrs} data-cta="ladder-{key}">{cta}{icon("arrow")}</a></li>'
        )
    return (
        f'<section class="section ld-sec" data-ix="ladder" data-nav="{t["eyebrow"]}" aria-labelledby="ladder-title"><div class="wrap">'
        f'<div class="section-head"><span class="eyebrow">{t["eyebrow"]}</span><h2 id="ladder-title">{t["title"]}</h2><p>{t["lead"]}</p></div>'
        f'<ol class="ld">{"".join(cards)}</ol></div></section>'
    )


def ladder_short(lang):
    code = lang if lang in LADDER_TEXT else "en"
    items = "".join(f"<li>{x}</li>" for x in LADDER_TEXT[code]["short"])
    return f'<ol class="ld-short" aria-label="{LADDER_TEXT[code]["eyebrow"]}">{items}</ol>'


KEY_STOP = {"a", "an", "the", "of", "to", "and", "or", "for", "with", "in", "on", "is", "are", "your", "you", "what", "how", "why", "de", "la", "le", "les", "des", "du", "et", "en", "pour", "un", "une", "vos", "votre", "à", "au", "aux", "ce", "qui", "que", "sur", "par", "est", "vs", "contre"}


def key_phrase(body):
    m = re.search(r"(<h1[^>]*>)(.*?)(</h1>)", body, flags=re.S)
    if not m:
        return body
    inner = m.group(2)
    if "chip-word" in inner:
        inner = inner.replace('class="chip-word"', 'class="chip-word key"', 1)
    elif "<em" in inner:
        inner = re.sub(r"<em(\s[^>]*)?>", lambda e: '<em class="key">' if not e.group(1) else e.group(0), inner, count=1)
    else:
        parts = re.split(r"(<[^>]+>)", inner)
        idx = max((i for i, x in enumerate(parts) if x.strip() and not x.startswith("<")), default=None)
        if idx is None:
            return body
        seg = parts[idx]
        lead, core, trail = re.match(r"(\s*)(.*?)([\s.?!]*)$", seg, flags=re.S).groups()
        if ":" in core and len(core.split(":", 1)[1].split()) <= 5:
            head, phrase = core.split(":", 1)
            pre, phrase = head + ":", phrase
        else:
            words = core.split(" ")
            take = words[-2:]
            while len(take) > 1 and take[0].lower().strip(",") in KEY_STOP:
                take = take[1:]
            pre, phrase = " ".join(words[: len(words) - len(take)]), " ".join(take)
            pre = pre + " " if pre else ""
        sp = re.match(r"(\s*)(.*)", phrase, flags=re.S)
        parts[idx] = f'{lead}{pre}{sp.group(1)}<span class="chip-word key">{sp.group(2)}</span>{trail}'
        inner = "".join(parts)
    return body[: m.start()] + m.group(1) + inner + m.group(3) + body[m.end():]


def split_headline(body):
    m = re.search(r'(<h1[^>]*class="display(?: [^"]*)?"[^>]*>)(.*?)(</h1>)', body, flags=re.S)
    if not m or "display-sm" in m.group(1):
        return body
    inner = m.group(2)
    parts = re.split(r"(<[^>]+>)", inner)
    out, idx, depth_chip = [], 0, 0
    for part in parts:
        if part.startswith("<"):
            if part.startswith("<span") and "chip-word" in part:
                depth_chip += 1
                out.append(part.replace('class="chip-word"', 'class="chip-word hw hw-chip"', 1))
            elif part.startswith("</span") and depth_chip:
                depth_chip -= 1
                out.append(part)
            else:
                out.append(part)
        elif depth_chip or not part.strip():
            out.append(part)
        else:
            def word(w):
                nonlocal idx
                if not w.strip():
                    return w
                idx += 1
                return f'<span class="hw" style="--w:{idx}" data-g="{w}">{w}</span>'
            out.append("".join(word(w) for w in re.split(r"(\s+)", part)))
    new = "".join(out)
    new = new.replace("hw hw-chip", f"hw hw-chip\" style=\"--w:{idx + 3}", 1) if "hw hw-chip" in new else new
    return body[: m.start(2)] + new + body[m.end(2):]


def hiw_logs(body, lang, pid):
    if pid != "how-it-works" or lang not in ("en", "fr"):
        return body
    logs = DEMO["sources"][0]["logs"][lang]
    n = [0]

    def one(m):
        i = n[0]
        n[0] += 1
        if i >= len(logs):
            return m.group(0)
        return m.group(0) + f'<p class="hl-log" data-type>&gt; {html.escape(logs[i])}</p>'

    return re.sub(r'(<section class="hl-station"[^>]*>.*?<div class="hl-copy">.*?<h3[^>]*>.*?</h3><p>.*?</p>)', one, body, flags=re.S)


def mark_wins(body):
    def table(m):
        tb = m.group(0)
        if 'class="win"' in tb:
            return tb
        heads = re.findall(r"<th[^>]*>(.*?)</th>", tb.split("<tbody", 1)[0], flags=re.S)
        idx = next((i for i, h in enumerate(heads) if "echolith" in strip_tags(h).lower()), None)
        feat = idx is None and 'class="is-featured"' in tb
        if idx is None and not feat:
            return tb
        def row(r):
            cells = re.findall(r"<td[^>]*>.*?</td>", r.group(0), flags=re.S)
            if not feat and len(cells) != len(heads):
                return r.group(0)
            out = r.group(0)
            for i, c in enumerate(cells):
                hit = (i == idx) if not feat else 'is-featured' in c
                if hit:
                    new = re.sub(r'<td class="([^"]*)"', r'<td class="\1 win"', c, count=1) if 'class="' in c.split(">", 1)[0] else c.replace("<td", '<td class="win"', 1)
                    out = out.replace(c, new, 1)
            return out
        head, _, rest = tb.partition("<tbody")
        rest = re.sub(r"<tr>.*?</tr>", row, rest, flags=re.S)
        return head + "<tbody" + rest
    return re.sub(r"<table\b.*?</table>", table, body, flags=re.S)


WIN_TEXT = {"en": "better", "fr": "meilleur"}


def data_tables(body, lang):
    def table(m):
        tb = m.group(0)
        if re.match(r"<table[^>]*class=", tb):
            return tb
        head, sep, rest = tb.partition("<tbody")
        labels = [strip_tags(h).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", head, flags=re.S)]
        def row(r):
            cells = re.findall(r"<t[dh][^>]*>.*?</t[dh]>", r.group(0), flags=re.S)
            out = []
            for i, c in enumerate(cells):
                if i == 0 and c.startswith("<td"):
                    c = re.sub(r"^<td([^>]*)>(.*)</td>$", r'<th scope="row"\1>\2</th>', c, flags=re.S)
                elif c.startswith("<td") and i < len(labels):
                    c = c.replace("<td", f'<td data-label="{html.escape(labels[i], quote=True)}"', 1)
                if 'class="win"' in c.split(">", 1)[0]:
                    c = c[: c.rfind("</td>")] + f'<span class="visually-hidden"> ({WIN_TEXT[lang]})</span></td>'
                out.append(c)
            return "<tr>" + "".join(out) + "</tr>"
        rest = re.sub(r"<tr>.*?</tr>", row, rest, flags=re.S)
        return head.replace("<table", '<table class="dt"', 1) + sep + rest
    return re.sub(r"<table\b.*?</table>", table, body, flags=re.S)


def draw_icons(body):
    def block(m):
        return re.sub(r"<(path|circle|rect|line|polyline|polygon)\b", r'<\1 pathLength="1"', m.group(0))
    return re.sub(r'<div class="glass audience">.*?<div class="card-icon">.*?</div>', block, body, flags=re.S)


FORCE_STACK = {"answers-title", "climb-title", "name-title", "story-title", "source-title", "receive-title", "samples-title", "steps-title", "who-title", "how-title", "labnotes-title"}


INVERT_SECTION = {
    "home": "geo-title", "how-it-works": "never-title", "audit": "audit-price", "about": "story-title", "proof": "proof-method",
    "checklist": "ck-how-title", "contact": "form-title", "solutions": "mix-title", "b2b": "b2b-example", "creators": "cr-example", "ecommerce": "ec-example",
    "from-blog": "from-blog-assets", "from-youtube": "from-youtube-assets", "from-podcast": "from-podcast-assets", "from-webinar": "from-webinar-assets",
    "pricing": "ladder-title", "security": "sec-receive", "resources": "res-start", "case-studies": "cs-1",
}


RAIL_STOP = {"a", "an", "the", "of", "to", "and", "is", "in", "for", "with", "what", "how", "de", "la", "le", "les", "des", "du", "et", "en", "pour", "ce", "qui", "que", "un", "une", "sur"}


def rail_label(text):
    head = text.split(":")[0].strip()
    if len(head) >= 8:
        text = head
    words, out = text.split(), []
    for w in words:
        if len(" ".join(out + [w])) > 34 and out:
            break
        out.append(w)
    full = len(out) == len(words)
    while not full and len(out) > 1 and (out[-1].lower().strip(",;.") in RAIL_STOP or out[-1][-1] in ",;") and len(" ".join(out[:-1])) >= 10:
        out.pop()
    return " ".join(out).rstrip(",;.")


RAIL_PAGES = {"home", "how-it-works", "about", "audit", "checklist", "pricing", "proof"}
RAIL_TEXT = {"en": "Page sections", "fr": "Sections de la page"}


def label_article_heads(body):
    used = set(re.findall(r'\sid="([^"]+)"', body))

    def one(m):
        attrs, inner = m.group(1), m.group(2)
        if "visually-hidden" in attrs or "data-rail-label" in attrs:
            return m.group(0)
        text = html.unescape(strip_tags(inner)).strip()
        idm = re.search(r'\sid="([^"]+)"', attrs)
        if idm and (idm.group(1) in ("rg-title", "related-title") or idm.group(1).startswith("nl-title")):
            return m.group(0)
        if not idm:
            slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFD", text.lower()).encode("ascii", "ignore").decode()).strip("-")[:48] or "section"
            while slug in used:
                slug += "-x"
            used.add(slug)
            attrs = f' id="{slug}"' + attrs
        return f'<h2{attrs} data-rail-label="{html.escape(rail_label(text), quote=True)}">{inner}</h2>'

    head, sep, tail = body.partition('<div id="cta">')
    head = re.sub(r"<h2(\s[^>]*)?>(.*?)</h2>", lambda m: one(re.match(r"<h2((?:\s[^>]*)?)>(.*?)</h2>", m.group(0), flags=re.S)), head, flags=re.S)
    return head + sep + tail


def dedupe_visual_text(body):
    norm = lambda t: re.sub(r"\s+", " ", html.unescape(t)).strip()
    clean = re.sub(r"<!--(?!vx:)[\s\S]*?-->|<script[\s\S]*?</script>|<style[\s\S]*?</style>", "", body)
    counts = {}
    for t in re.findall(r">([^<]+)<", clean):
        k = norm(t)
        if len(k) >= 12:
            counts[k] = counts.get(k, 0) + 1
    seen_outside = set()
    parts = re.split(r"(<!--vx:start-->|<!--vx:end-->)", body)
    depth = 0
    for i, part in enumerate(parts):
        if part == "<!--vx:start-->":
            depth += 1
        elif part == "<!--vx:end-->":
            depth -= 1
        elif depth == 0:
            for t in re.findall(r">([^<]+)<", part):
                seen_outside.add(norm(t))
    kept = set()
    out = []
    depth = 0
    for part in parts:
        if part == "<!--vx:start-->":
            depth += 1
            continue
        if part == "<!--vx:end-->":
            depth -= 1
            continue
        if depth == 0:
            out.append(part)
            continue

        def sub(m):
            prev, text = m.group(1), m.group(2)
            k = norm(text)
            if len(k) < 12 or counts.get(k, 0) < 2 or re.match(r"<(?:text|tspan|title|option|textarea|script|style)\b", prev):
                return m.group(0)
            if k not in seen_outside and k not in kept:
                kept.add(k)
                return m.group(0)
            lead = text[: len(text) - len(text.lstrip())]
            trail = text[len(text.rstrip()) :]
            if re.match(r"<(?:a|button)\b", prev) and "aria-label" not in prev:
                prev = prev[:-1] + f' aria-label="{html.escape(k, quote=True)}">'
            return f'{prev}{lead}<span data-dup="{html.escape(k, quote=True)}" aria-hidden="true"></span>{trail}'

        out.append(re.sub(r"(<[^<>]+>)([^<]+)(?=<)", sub, part))
    return "".join(out)


def dedupe_labels(body):
    seen = set()

    def sub(m):
        tag, cls, inner = m.group(1), m.group(2), m.group(3)
        key = html.unescape(strip_tags(inner)).strip()
        if len(key) < 12 or key not in seen:
            seen.add(key)
            return m.group(0)
        return f'<{tag} class="{cls}" data-label="{html.escape(key, quote=True)}"></{tag}>'

    return re.sub(r'<(span|p) class="((?:vx-label|sample-badge)[^"]*)">((?:(?!</\1>).)*)</\1>', sub, body, flags=re.S)


def rail_targets(body, pid, kind):
    is_article = kind == "article" or pid.startswith(("blog/", "teardowns/"))
    if not is_article and pid not in RAIL_PAGES:
        return []
    return [(m.group(2), html.unescape(m.group(1))) for m in re.finditer(r'<(?:section|h2)(?=[^>]*\sdata-rail-label="([^"]*)")(?=[^>]*\sid="([^"]+)")[^>]*>', body)]


def rail_nav(lang, targets):
    if len(targets) < 3:
        return ""
    items = "".join(
        f'<li><a href="#{t}" data-rail-link data-jump-to="{i + 1:02d}"><span class="rail-t"><span class="rail-n">{i + 1:02d}</span> <span class="rail-l">{html.escape(l)}</span></span><i aria-hidden="true"></i></a></li>' for i, (t, l) in enumerate(targets)
    )
    return f'<nav class="rail" data-rail data-module="rail" aria-label="{RAIL_TEXT[lang]}"><ol>{items}</ol></nav>'


def anatomy(body, pid):
    count = [0]
    split_n = [0]
    target = INVERT_SECTION.get(pid)
    found = [False]

    def one(m):
        attrs, inner = m.group(1), m.group(2)
        cls = re.search(r'class="([^"]*)"', attrs).group(1)
        if "page-hero" in cls or "hero" in cls.split() or "cta-band" in cls:
            return m.group(0)
        label = re.search(r'aria-labelledby="([^"]*)"', attrs)
        if target and label and label.group(1) == target and "band-invert" not in cls:
            attrs = attrs.replace(f'class="{cls}"', f'class="{cls} band-invert"', 1)
            found[0] = True
        elif "band-invert" in cls:
            found[0] = True
        sid_m = re.search(r'aria-labelledby="([^"]*)"', attrs)
        label_id = sid_m.group(1) if sid_m else ""
        if sid_m and sid_m.group(1) in FORCE_STACK and "data-layout=" not in attrs:
            attrs += ' data-layout="stack"'
        if "data-layout=" not in attrs and "section-head" in inner:
            grid = re.search(r'class="[^"]*\b(?:grid(?:-[234])?|tiers|facts|labnotes|ld|bx-cat|gl-letter|reveal-group)\b', inner)
            visual = re.search(r'class="(?:vx|demo|mix|calc2|tbl-wrap|table-wrap|answer-block|faq|finder|wrap split|glass answer-block|prose)\b|class="[^"]*\b(?:vx|split|faq)\b', inner)
            if visual and not grid:
                split_n[0] += 1
                attrs += f' data-layout="split" data-flip="{split_n[0] % 2}"'
            else:
                attrs += ' data-layout="stack"'
        if '<span class="eyebrow">' in inner:
            count[0] += 1
            eb = re.search(r'<span class="eyebrow">(.*?)</span>', inner, flags=re.S)
            nav_m = re.search(r'data-nav="([^"]*)"', attrs)
            label = nav_m.group(1) if nav_m else strip_tags(eb.group(1)).strip() if eb else ""
            if label:
                attrs = re.sub(r'\sdata-nav="[^"]*"', "", attrs) + f' data-rail-label="{html.escape(rail_label(label), quote=True)}"'
                if not re.search(r'\sid="', attrs) and label_id:
                    attrs += f' id="s-{label_id}"'
        return f"<section{attrs}>{inner}</section>"

    out = re.sub(r"<section(\s[^>]*class=\"section[^>]*)>(.*?)</section>", one, body, flags=re.S)

    def scroller(m):
        cap = re.search(r"<caption[^>]*>(.*?)</caption>", m.group(2), flags=re.S)
        label = "Table: " + html.escape(strip_tags(cap.group(1)), quote=True) if cap else "Table"
        return f'<div class="{m.group(1)}" role="region" aria-label="{label}" tabindex="0">{m.group(2)}'

    out = re.sub(r'<div class="((?:tbl|table)-wrap)">(<table.*?</table>)', scroller, out, flags=re.S)
    return out, found[0]


def resolve(body, lang):
    def block(m):
        pid = m.group(1)
        return m.group(2) if exists(lang, pid) else ""

    body = re.sub(r"<!--if:([a-z0-9/-]+)-->(.*?)<!--endif-->", block, body, flags=re.S)

    def anchor(m):
        pid, inner = m.group(1), m.group(2)
        if pid in PAGES and exists(lang, pid):
            return m.group(0)
        return inner

    body = re.sub(r'<a[^>]*?href="@([a-z0-9/-]+)[^"]*"[^>]*>(.*?)</a>', anchor, body, flags=re.S)
    body = re.sub(r'(href|action)="@([a-z0-9/-]+)', lambda m: f'{m.group(1)}="{url(lang, m.group(2))}', body)
    body = re.sub(r"\{\{list:([a-z]+)\}\}", lambda m: listing(lang, m.group(1)), body)
    body = body.replace("{{booknote}}", UI[lang]["book_note"])
    body = body.replace('href="@@book"', f'href="{book_href(lang)}" {BOOK_ATTRS}')
    body = body.replace("@@book", book_href(lang))
    body = re.sub(r"\{\{photo:([a-z]+)(\|eager)?\}\}", lambda m: photo(lang, m.group(1), bool(m.group(2))), body)
    body = body.replace("@@email", EMAIL)
    body = body.replace("{{audit_request}}", audit_request(lang))
    body = body.replace("{{newsletter}}", newsletter_block(lang, "inline", "inline"))
    body = body.replace("{{ladder}}", ladder_block(lang))
    body = body.replace("{{demo}}", demo_block(lang))
    body = body.replace("{{blogindex}}", blog_index(lang)).replace("{{glossindex}}", glossary_index(lang)).replace("{{mix}}", mix_block(lang))
    body = body.replace("{{labnotes}}", labnotes_block(lang))
    body = body.replace("{{teaser}}", teaser_block(lang, "teaser"))
    body = body.replace("{{calc}}", calc_block(lang))
    body = body.replace("{{explainer}}", explainer(lang))
    body = body.replace("{{checklist_items}}", checklist_items(lang))
    body = body.replace("{{proof_questions}}", proof_questions(lang)).replace("{{proof_chart}}", proof_chart(lang)).replace("{{proof_log}}", proof_log(lang)).replace("{{proof_screens}}", proof_screens(lang)).replace("{{proof_changelog}}", proof_changelog(lang)).replace("{{case_studies}}", case_studies(lang))
    body = body.replace("{{checklist_form_top}}", checklist_form(lang, "top")).replace("{{checklist_form_bottom}}", checklist_form(lang, "bottom"))
    body = body.replace("@@contact_action", CONTACT_ACTION).replace("@@leads_action", LEADS_ACTION)
    body = body.replace("@@linkedin", LINKEDIN)
    body = re.sub(r"\{\{icon:([a-z]+)(?:\|([a-z -]+))?\}\}", lambda m: icon(m.group(1), m.group(2) or ""), body)
    body = body.replace("{{cta_band}}", cta_band(lang))
    return body


LIST_TEXT = {
    "en": {"read": "Read", "min": "min read", "by": "By", "updated": "Updated", "in_short": "In short", "author": "Hamza Bentarhlia", "related": "Keep reading", "verified": "Sources last verified"},
    "fr": {"read": "Lire", "min": "min de lecture", "by": "Par", "updated": "Mis à jour le", "in_short": "En bref", "author": "Hamza Bentarhlia", "related": "À lire ensuite", "verified": "Sources vérifiées le"},
}
MONTHS_SHORT = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "fr": ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."],
}
MONTHS = {
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
}


def card_date(lang, iso):
    y, m, d = iso.split("-")
    month = MONTHS_SHORT.get(lang, MONTHS_SHORT["en"])[int(m) - 1]
    return f'<time datetime="{iso}"><span>{int(d)} {month}</span> {y}</time>'


def human_date(lang, iso):
    y, m, d = iso.split("-")
    month = MONTHS[lang][int(m) - 1]
    if lang == "en":
        return f"{month} {int(d)}, {y}"
    return f"{int(d)} {month} {y}"


def children(lang, hub):
    items = []
    for pid in PAGES:
        if pid.startswith(hub + "/") and exists(lang, pid):
            meta, body = parse_page(source_path(lang, pid))
            items.append((pid, meta, body))
    if hub in ("blog", "teardowns"):
        items.sort(key=lambda x: x[1].get("date", ""), reverse=True)
    else:
        items.sort(key=lambda x: strip_tags(x[1].get("h1", x[1]["title"])).lower())
    return items


def reading_time(body):
    return max(3, round(len(strip_tags(body).split()) / 220))


def listing(lang, hub):
    t = LIST_TEXT[lang]
    cards = []
    for pid, meta, body in children(lang, hub):
        title = meta.get("h1", meta["title"])
        summary = meta.get("summary", meta["description"])
        kicker = meta.get("kicker", "")
        extra = f'<span class="kicker">{kicker}</span>' if kicker else ""
        foot = ""
        if hub in ("blog", "teardowns"):
            foot = f'<p class="card-meta">{human_date(lang, meta["date"])} · {reading_time(body)} {t["min"]}</p>'
        cover = f'<div class="card-cover" data-anim>{art.cover_svg(pid)}</div>' if hub == "blog" else ""
        cards.append(
            f'<a class="glass card list-card" href="{url(lang, pid)}">{cover}{extra}<h3>{strip_tags(title)}</h3><p>{summary}</p>{foot}'
            f'<span class="card-link">{t["read"]}{icon("arrow")}</span></a>'
        )
    cls = "grid grid-3" if hub in ("blog", "compare", "teardowns") else "grid grid-3 glossary-grid"
    return f'<div class="{cls}">{"".join(cards)}</div>'


def article_wrap(lang, pid, meta, body):
    if meta.get("kind") == "term":
        body = gloss_table(lang, pid, meta) + body
    t = LIST_TEXT[lang]
    hub = pid.split("/")[0]
    hub_label = UI[lang].get(hub, hub)
    about = url(lang, "about") if exists(lang, "about") else None
    author = f'<a class="text-link" href="{about}" rel="author">{t["author"]}</a>' if about else t["author"]
    meta_line = ""
    avatar = f'<a class="byline-avatar" href="{about}" tabindex="-1" aria-hidden="true">{photo(lang, "avatar")}</a>' if about else ""
    if meta.get("date"):
        meta_line = (
            f'<p class="article-meta">{avatar}<span>{t["by"]} {author} · <time datetime="{meta.get("modified", meta["date"])}">{t["updated"]} {human_date(lang, meta.get("modified", meta["date"]))}</time>'
            + (f' · <time datetime="{meta["verified"]}" data-verified>{t["verified"]} {human_date(lang, meta["verified"])}</time>' if meta.get("verified") else "")
            + f' · {reading_time(body)} {t["min"]}</span></p>'
        )
    short = ""
    if meta.get("in_short"):
        short = f'<aside class="glass in-short" aria-label="{t["in_short"]}"><span class="kicker">{t["in_short"]}</span><p>{meta["in_short"]}</p></aside>'
    related = ""
    sibs = [c for c in children(lang, hub) if c[0] != pid][:3] if hub == "blog" else []
    if sibs:
        cards = "".join(
            f'<a class="glass card list-card" href="{url(lang, c[0])}"><h3>{strip_tags(c[1].get("h1", c[1]["title"]))}</h3><span class="card-link">{t["read"]}{icon("arrow")}</span></a>'
            for c in sibs
        )
        related = f'<section class="section" aria-labelledby="related-title"><div class="wrap"><h2 id="related-title" class="kicker" style="margin-bottom:20px">{t["related"]}</h2><div class="grid grid-3">{cards}</div></div></section>'
    kicker = meta.get("kicker", hub_label)
    cover_block = ""
    if hub == "blog":
        order = sorted(c[0] for c in children(lang, hub))
        cname = COVER_POOL[order.index(pid) % len(COVER_POOL)] if pid in order else COVER_POOL[0]
        cover_block = f'<div class="article-cover" data-anim>{pic(lang, cname, "3x2", "(max-width: 900px) 92vw, 760px", "im-cover", eager=True, deco=True)}</div>'

    crumbs = f'<nav class="crumbs" aria-label="Breadcrumb"><a href="{url(lang, hub)}">{hub_label}</a></nav>' if "/" in pid and exists(lang, hub) else ""
    return f'''<article>
<header class="page-hero article-hero"><div class="wrap narrow">
{crumbs}
<span class="eyebrow">{kicker}</span>
<h1 class="display display-sm">{meta.get("h1", meta["title"])}</h1>
{meta_line}
{cover_block}
{short}
</div></header>
<div class="wrap narrow article-body prose"{' data-module="article"' if hub in ("blog", "teardowns") else ""}>
{article_cta(lang, pid, body)}

{newsletter_block(lang, pid, "post") if hub == "blog" else ""}
{post_nav(lang, pid)}
</div>
</article>
{related}'''


def strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def faq_entities(body):
    items = re.findall(r'<details(?: class="faq-item")?>\s*<summary>(.*?)</summary>\s*<div(?: class="faq-a")?>(.*?)</div>\s*</details>', body, flags=re.S)
    return [
        {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
        for q, a in items
    ]


def og_image(lang, pid, meta):
    if meta.get("image"):
        return meta["image"]
    own = f"/assets/og/{pid}-{lang}.jpg"
    return own if (OUT / own.lstrip("/")).exists() else f"/assets/og/home-{lang}.jpg"


COLLECTION_HUBS = {"blog", "glossary", "compare", "solutions", "teardowns", "resources", "case-studies"}


def schema(lang, pid, meta, body):
    org_id = DOMAIN + "/#organization"
    person_id = DOMAIN + "/#founder"
    page_url = abs_url(lang, pid)
    graph = [
        {
            "@type": "Organization",
            "@id": org_id,
            "name": "Echolith",
            "url": DOMAIN + "/",
            "logo": {"@type": "ImageObject", "url": DOMAIN + "/logo.svg"},
            "image": DOMAIN + "/assets/og/home-en.jpg",
            "alternateName": "Echolith Studio",
            "slogan": "What you say, set in stone.",
            "email": EMAIL,
            "description": "Echolith is a GEO, SEO and content creation studio. It turns one source, such as a blog post, YouTube video, podcast episode or webinar, into 10 to 28 or more assets built to be cited by AI answer engines and ranked by search engines.",
            "founder": {"@type": "Person", "@id": person_id, "name": "Hamza Bentarhlia", "jobTitle": "Founder", "image": DOMAIN + "/assets/img/founder-portrait-608.jpg", "sameAs": [LINKEDIN]},
            "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": EMAIL, "url": CAL_URL, "availableLanguage": [LANG_ENGLISH[l] for l in ACTIVE_LANGS]},
            "address": {"@type": "PostalAddress", "addressLocality": "Fès", "addressCountry": "MA"},
            "areaServed": "Worldwide",
            "knowsLanguage": ACTIVE_LANGS,
            "sameAs": [LINKEDIN],
            "knowsAbout": ["Generative Engine Optimization", "Answer Engine Optimization", "Search Engine Optimization", "Content strategy", "AI citation tracking"],
        },
        {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "Echolith", "inLanguage": ACTIVE_LANGS, "publisher": {"@id": org_id}},
        {
            "@type": "WebPage",
            "@id": page_url + "#webpage",
            "url": page_url,
            "name": meta["title"],
            "description": meta["description"],
            "inLanguage": lang,
            "isPartOf": {"@id": DOMAIN + "/#website"},
            "about": {"@id": org_id},
            "dateModified": meta.get("modified", BUILD_DATE),
        },
    ]
    if pid in COLLECTION_HUBS:
        items = [(c[0], c[1]) for c in children(lang, pid)] if pid in ("blog", "glossary", "compare", "teardowns") else []
        coll = {"@type": "CollectionPage", "@id": page_url + "#collection", "url": page_url, "name": meta["title"], "description": meta["description"], "inLanguage": lang, "isPartOf": {"@id": DOMAIN + "/#website"}, "publisher": {"@id": org_id}}
        if items:
            coll["mainEntity"] = {"@type": "ItemList", "numberOfItems": len(items), "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": abs_url(lang, p), "name": strip_tags(m.get("h1", m["title"]))} for i, (p, m) in enumerate(items)]}
        graph.append(coll)
    crumbs = [{"@type": "ListItem", "position": 1, "name": UI[lang]["home_crumb"], "item": abs_url(lang, "home")}]
    if "/" in pid and exists(lang, pid.split("/")[0]):
        hub = pid.split("/")[0]
        crumbs.append({"@type": "ListItem", "position": 2, "name": UI[lang].get(hub, hub), "item": abs_url(lang, hub)})
    if pid != "home":
        crumbs.append({"@type": "ListItem", "position": len(crumbs) + 1, "name": strip_tags(meta.get("crumb", meta.get("h1", meta["title"]))), "item": page_url})
    graph.append({"@type": "BreadcrumbList", "@id": page_url + "#breadcrumb", "itemListElement": crumbs})
    extras = [x.strip() for x in meta.get("schema", "").split(",") if x.strip()]
    if "person" in extras:
        graph.append({
            "@type": "Person",
            "@id": person_id,
            "name": "Hamza Bentarhlia",
            "jobTitle": "Founder",
            "image": DOMAIN + "/assets/img/founder-portrait-608.jpg",
            "worksFor": {"@id": org_id},
            "homeLocation": {"@type": "Place", "name": "Fès, Morocco"},
            "sameAs": [LINKEDIN],
            "knowsAbout": ["Customer retention", "Business intelligence", "Automation", "Generative Engine Optimization"],
        })
    if "audit" in extras:
        graph.append({
            "@type": "Service",
            "@id": page_url + "#service",
            "name": "AI Citation Audit",
            "serviceType": "Generative Engine Optimization audit",
            "description": meta["description"],
            "provider": {"@id": org_id},
            "areaServed": "Worldwide",
            "offers": {
                "@type": "Offer",
                "name": "AI Citation Audit",
                "price": str(SITE["auditPriceEur"]),
                "priceCurrency": "EUR",
                "url": page_url,
                "availability": "https://schema.org/InStock",
            },
        })
    if "service" in extras:
        offers = [
            ("Etch", "2500", "1 source per month, 10 assets per source: 2 long-form articles and 8 LinkedIn assets, editorial review, monthly citation check, delivery in 5 business days."),
            ("Carve", "5500", "1 source per month, 20 to 24 assets per source: a 4-article cluster and 12 to 16 social assets, schema markup and internal linking, monthly citation check, monthly strategy call."),
            ("Monolith", "12000", "2 or more sources per month, 28 or more assets per source, competitor comparison program, citation dashboard, dedicated operator and weekly calls, delivery in 3 to 4 business days."),
        ]
        graph.append({
            "@type": "Service",
            "@id": DOMAIN + "/#service",
            "name": "Echolith GEO, SEO and content system",
            "serviceType": "Generative Engine Optimization",
            "provider": {"@id": org_id},
            "areaServed": "Worldwide",
            "offers": [
                {
                    "@type": "Offer",
                    "name": name,
                    "description": desc,
                    "priceCurrency": "EUR",
                    "priceSpecification": {"@type": "UnitPriceSpecification", "price": price, "priceCurrency": "EUR", "unitText": "MONTH", **({"minPrice": price} if name == "Monolith" else {})},
                }
                for name, price, desc in offers
            ],
        })
    if (meta.get("kind") == "article" or "article" in meta.get("schema", "")) and meta.get("date"):
        graph.append({
            "@type": "BlogPosting" if pid.startswith(("blog/", "teardowns/")) else "Article",
            "@id": page_url + "#article",
            "headline": strip_tags(meta.get("h1", meta["title"]))[:110],
            "description": meta["description"],
            "inLanguage": lang,
            "mainEntityOfPage": {"@id": page_url + "#webpage"},
            "author": {"@type": "Person", "@id": person_id, "name": "Hamza Bentarhlia", "jobTitle": "Founder", "image": DOMAIN + "/assets/img/founder-portrait-608.jpg", "url": abs_url(lang, "about") if exists(lang, "about") else DOMAIN + "/", "sameAs": [LINKEDIN]},
            "publisher": {"@id": org_id},
            **({"datePublished": meta["date"], "dateModified": meta.get("modified", meta["date"])} if meta.get("date") else {}),
            "image": DOMAIN + og_image(lang, pid, meta),
        })
    if pid == "glossary":
        terms = children(lang, "glossary")
        graph.append({
            "@type": "DefinedTermSet",
            "@id": page_url + "#termset",
            "name": strip_tags(meta.get("h1", meta["title"])),
            "url": page_url,
            "inLanguage": lang,
            "hasDefinedTerm": [{"@type": "DefinedTerm", "name": strip_tags(m.get("h1", m["title"])), "description": strip_tags(m.get("in_short") or m["description"]), "url": abs_url(lang, p)} for p, m, _ in terms],
        })
    if meta.get("kind") == "term":
        graph.append({"@type": "DefinedTerm", "name": strip_tags(meta.get("h1", meta["title"])), "description": meta["description"], "inDefinedTermSet": abs_url(lang, "glossary") + "#termset", "url": page_url})
    graph.extend(video_objects(lang, pid, body))
    faqs = faq_entities(body)
    if faqs:
        graph.append({"@type": "FAQPage", "@id": page_url + "#faq", "mainEntity": faqs})
    return "".join('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", **node}, ensure_ascii=False, separators=(",", ":")) + "</script>" for node in graph)


def head(lang, pid, meta, body, critical, css_v, js_v):
    alts = [] if pid == "404" else alternates(pid)
    hreflang = "".join(f'<link rel="alternate" hreflang="{l}" href="{abs_url(l, pid)}">' for l in alts)
    if "en" in alts:
        hreflang += f'<link rel="alternate" hreflang="x-default" href="{abs_url("en", pid)}">'
    robots = ('<meta name="robots" content="noindex, nofollow">' if pid == "login" else '<meta name="robots" content="noindex, follow">') if meta.get("noindex") else ""
    fonts = ["instrument-serif"]
    preload = "".join(f'<link rel="preload" href="/assets/fonts/{f}.woff2" as="font" type="font/woff2" crossorigin>' for f in fonts)
    og_alt = "".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in alts if l != lang)
    title = html.escape(meta["title"], quote=True)
    desc = html.escape(meta["description"], quote=True)
    image = DOMAIN + og_image(lang, pid, meta)
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}{"" if pid == "404" else f'<link rel="canonical" href="{abs_url(lang, pid)}">'}
{feed_link(lang, pid)}{hreflang}
<meta name="theme-color" content="#0D2621" media="(prefers-color-scheme: dark)">
<meta name="theme-color" content="#F3EEE3" media="(prefers-color-scheme: light)">
<meta property="og:type" content="{meta.get("og_type", "website")}">
<meta property="og:site_name" content="Echolith">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
{"" if pid == "404" else f'<meta property="og:url" content="{abs_url(lang, pid)}">'}
<meta property="og:image" content="{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}">
<meta property="og:locale" content="{LOCALE[lang]}">{og_alt}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{image}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.json">
<script>(function(d){{d.classList.add("js");try{{var t=localStorage.getItem("kx-theme");if(t==="light"||t==="dark")d.dataset.theme=t}}catch(e){{}}window.kxPic=function(){{var m=d.dataset.theme;document.querySelectorAll("source[data-m]").forEach(function(s){{var w=s.dataset.w||"",q=m?(s.dataset.m===m?(w||"all"):"not all"):((w?w+" and ":"")+"(prefers-color-scheme: "+s.dataset.m+")");if(s.media!==q)s.media=q}})}};try{{if(sessionStorage.getItem("kx-in"))d.classList.add("no-entry");else sessionStorage.setItem("kx-in","1")}}catch(e){{}}}})(document.documentElement)</script>
{preload}
<style>{critical}</style>
<link rel="preload" href="/assets/css/site.css?v={css_v}" as="style" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="/assets/css/site.css?v={css_v}"></noscript>
<script type="module" src="/assets/js/site.js?v={js_v}"></script>
{"" if pid == "404" else schema(lang, pid, meta, body)}'''


ANALYTICS = (
    '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
    'gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied"});'
    'window.kxLoadGA=function(){if(window.kxGA)return;window.kxGA=1;gtag("consent","update",{analytics_storage:"granted"});'
    'gtag("js",new Date());gtag("config","%s");var s=document.createElement("script");s.async=true;'
    's.src="https://www.googletagmanager.com/gtag/js?id=%s";document.head.appendChild(s)};'
    'try{var c=JSON.parse(localStorage.getItem("kx-consent")||"null");if(c&&c.t>Date.now()-15768e6){window.kxConsent=c.v;'
    'if(c.v==="granted")addEventListener("load",function(){setTimeout(window.kxLoadGA,800)})}}catch(e){}</script>' % (GA_ID, GA_ID)
)


def consent_banner(lang):
    t = UI[lang]
    return (
        f'<div class="consent" data-consent role="region" aria-label="{t["consent_label"]}" hidden>'
        f'<p>{t["consent_text"]} <a href="{url(lang, "cookies")}">{t["consent_more"]}</a></p>'
        f'<div class="consent-actions"><button type="button" class="btn btn-ghost btn-sm" data-consent-choice="granted">{t["consent_yes"]}</button>'
        f'<button type="button" class="btn btn-ghost btn-sm" data-consent-choice="denied">{t["consent_no"]}</button></div></div>'
    )


def mirror_path(d, w):
    tokens = re.findall(r"[MLHVCSQTZmlhvcsqtz]|-?\d*\.?\d+", d)
    out, cmd, idx = [], None, 0
    for tok in tokens:
        if tok.isalpha():
            cmd, idx = tok, 0
            out.append(tok)
            continue
        val = float(tok)
        if cmd == "H" or (cmd in "MLCSQT" and idx % 2 == 0):
            val = w - val
        idx += 1
        out.append(f"{val:g}")
    return " ".join(out)


def mirror_svg(svg):
    vb = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', svg)
    if not vb:
        return svg
    w = float(vb.group(1))

    def rect(m):
        tag = m.group(0)
        x = re.search(r' x="([\d.-]+)"', tag)
        wd = re.search(r' width="([\d.-]+)"', tag)
        if x and wd:
            tag = tag.replace(x.group(0), f' x="{w - float(x.group(1)) - float(wd.group(1)):g}"', 1)
        return tag

    def text(m):
        tag = m.group(0)
        x = re.search(r' x="([\d.-]+)"', tag)
        if x:
            tag = tag.replace(x.group(0), f' x="{w - float(x.group(1)):g}"', 1)
        return tag

    svg = re.sub(r"<rect\b[^>]*>", rect, svg)
    svg = re.sub(r"<text\b[^>]*>", text, svg)
    svg = re.sub(r'(<circle\b[^>]*?) cx="([\d.-]+)"', lambda m: f'{m.group(1)} cx="{w - float(m.group(2)):g}"', svg)
    svg = re.sub(r' d="([^"]+)"', lambda m: f' d="{mirror_path(m.group(1), w)}"', svg)
    return svg


def mirror_diagrams(body):
    return re.sub(r'<svg class="frag-lines".*?</svg>|<svg class="hero-pipe".*?</svg>|<figure class="glass diagram[^"]*"[^>]*>\s*<svg.*?</svg>', lambda m: mirror_svg(m.group(0)), body, flags=re.S)


HERO_KINDS = {"split", "stage", "backdrop", "editorial"}


def decorate(body, pid, meta, lang):
    body = re.sub(r"\{\{v:([a-z0-9-]+)\}\}", lambda m: visuals.render(m.group(1), lang), body)
    body = re.sub(r"\{\{video:([a-z0-9{}-]+)(?:\|([a-z0-9 -]*))?(?:\|([a-z]+))?\}\}", lambda m: video(lang, m.group(1).replace("{lang}", lang), m.group(2) or "", m.group(3) or ""), body)
    body = re.sub(r"\{\{band:([a-z0-9{}-]+)\}\}", lambda m: band(lang, m.group(1)), body)
    body = re.sub(r"\{\{img:([^}]+)\}\}", lambda m: img_macro(lang, m.group(1)), body)
    body = re.sub(r"\{\{slot:([a-z0-9-]+)(?:\|([a-z0-9 -]+))?\}\}", lambda m: photo_slot(lang, m.group(1), m.group(2) or ""), body)
    body = re.sub(r"\{\{video:([a-z0-9-]+)(?:\|([a-z0-9 -]*))?(?:\|([a-z]+))?\}\}", lambda m: video(lang, m.group(1).replace("{lang}", lang), m.group(2) or "", m.group(3) or ""), body)
    body = re.sub(r"\{\{slot:([a-z0-9-]+)(?:\|([a-z0-9 -]+))?\}\}", lambda m: photo_slot(lang, m.group(1), m.group(2) or ""), body)
    if pid.startswith("compare/") and lang in ("en", "fr"):
        body = body.replace('<div class="vs">', '<div class="vs" data-module="verdict" data-ix="verdict" data-lang="' + lang + '">', 1)
    vis = meta.get("visual", "")
    inline = ""
    if vis.startswith("#"):
        found = re.search(r'<(\w+)[^>]*\bid="%s".*?</\1>\n?' % re.escape(vis[1:]), body, re.S)
        if found:
            inline = found.group(0).strip()
            body = body.replace(found.group(0), "", 1)
    head = re.search(r'<section class="page-hero[^"]*"[^>]*>\n<div class="wrap">', body)
    if head:
        end = body.find("</div>\n</section>", head.end())
        copy = body[head.end() : end]
        if meta.get("case") == "sentence":
            copy = re.sub(r'(<h1[^>]*class="display)', r"\1 display-sentence", copy, count=1)
        kind = meta.get("hero", "")
        if vis.startswith("img:"):
            _, iname, icrop = vis.split(":")
            panel = pic(lang, iname, icrop, "(max-width: 900px) 92vw, 44vw", "hero-im", eager=True)
        else:
            panel = inline or (visuals.render(vis, lang) if vis else "")
        section = head.group(0)
        if kind in HERO_KINDS and panel:
            section = section.replace('class="page-hero', f'class="page-hero hero-{kind}', 1)
            if kind in ("split", "editorial"):
                inner = f'<div class="hero-grid"><div class="hero-copy">{copy}</div><div class="hero-visual">{panel}</div></div>'
            elif kind == "stage":
                inner = f'<div class="hero-copy">{copy}</div><div class="hero-visual">{panel}</div>'
            else:
                inner = f'<div class="hero-visual" aria-hidden="true">{panel}</div><div class="hero-copy">{copy}</div>'
            body = body[: head.start()] + section + inner + body[end:]
        else:
            body = body[: head.start()] + section + copy + body[end:]
    count = [0]

    def sep(m):
        count[0] += 1
        return "</section>\n" + (art.divider(count[0]) if count[0] in (2, 6) else "") + "\n<section"

    body = re.sub(r"</section>\s*\n\s*<section", sep, body)
    return body


def fr_typo(text):
    text = re.sub(r" ([?!;:»])", "\u202f\\1", text)
    text = text.replace("« ", "«\u202f")
    text = re.sub(r"(\d) (\d{3})\b", "\\1\u202f\\2", text)
    text = re.sub(r"(\d) €", "\\1\u00a0€", text)
    return text


VCSS = {}


def visual_css(body, pid=""):
    used = visuals.modules_in(body)
    if (pid.startswith("blog/") or pid.startswith("teardowns/")) and "blog" not in used:
        used = sorted(used + ["blog"])
    used = sorted(set(used + [k for k in ("ix-" + m for m in re.findall(r'data-ix="([a-z]+)"', body)) if k in VCSS]))
    if not used:
        return ""
    return VCSS["kit"] + "".join(VCSS.get(n, "") for n in used)


AR_LATIN = r"[A-Za-z][A-Za-z0-9.+&-]*(?:\s(?:[A-Z][A-Za-z0-9.+&-]*|AI))*"


def ar_latin_plain(text):
    return re.sub(r"(?<![\w\u0600-\u06FF])و\u200c?\s?(?=[A-Za-z])", "و ", text)


def ar_latin(body):
    def text_node(m):
        t = re.sub(r"(?<![\w\u0600-\u06FF])و\u200c?\s?(" + AR_LATIN + ")", r"و <bdi>\1</bdi>", m.group(1))
        return ">" + t + "<"
    def attr(m):
        return m.group(1) + '="' + ar_latin_plain(m.group(2)) + '"'
    parts = re.split(r"(<svg\b.*?</svg>|<script\b.*?</script>|<style\b.*?</style>)", body, flags=re.S)
    out = []
    for i, part in enumerate(parts):
        if i % 2:
            out.append(re.sub(r">([^<]+)<", lambda m: ">" + ar_latin_plain(m.group(1)) + "<", part))
        else:
            part = re.sub(r">([^<]+)<", text_node, part)
            out.append(re.sub(r'\b(aria-label|alt|title|content|placeholder|data-tip)="([^"]*)"', attr, part))
    return "".join(out)


SOLUTION_PIDS = {"solutions", "b2b", "creators", "ecommerce", "from-blog", "from-youtube", "from-podcast", "from-webinar"}
LEAD_VIDEO = {"audit": "report-{lang}", "echo-test": "echo-{lang}", "glossary": "glossary-{lang}", **{p: "walk-pipeline-{lang}" for p in SOLUTION_PIDS}}
LEAD_BAND = {"pricing": "film-saffron", "proof": "film-dust", "case-studies": "film-relief", "audit": "film-fountain", "contact": "film-cedar-door", "resources": "film-loom", "how-it-works": "film-plaster", **{p: "film-dusk-keys" for p in SOLUTION_PIDS}}


LEAD_IMAGE = {"how-it-works": "{{img:arcade-channel|21x9|100vw|im-bleed|deco}}"}


def lead_media(body, lang, pid):
    lead = f'<div class="vid-lead"><div class="wrap">{{{{video:{LEAD_VIDEO[pid]}|vid-lead-v}}}}</div></div>' if pid in LEAD_VIDEO else ""
    bandm = LEAD_IMAGE.get(pid) or (f"{{{{band:{LEAD_BAND[pid]}}}}}" if pid in LEAD_BAND else "")
    if not lead and not bandm:
        return body
    i = body.find("</section>")
    return body if i < 0 else body[: i + 10] + "\n" + lead + bandm + body[i + 10 :]


def render(lang, pid, critical, css_v, js_v):
    meta, body = parse_page(source_path(lang, pid))
    body = lead_media(body, lang, pid)
    body = decorate(body, pid, meta, lang)
    if pid == "home":
        still = '<div class="stone-still" aria-hidden="true"></div>'
        body = body.replace(still, still + pic(lang, "pavilion-pool", "21x9", "100vw", "hero-photo", eager=True, deco=True, mobile=("spiral-dome", "9x16", 700), only=("dark",)), 1)
        body = body.replace('<span class="sig-play"></span>', pic(lang, "spiral-dome", "16x10", "(max-width: 900px) 92vw, 40vw", "sig-im", deco=True), 1)
    if lang == "fr":
        body = re.sub(r">([^<]+)<", lambda m: ">" + fr_typo(m.group(1)) + "<", body)
        meta = {k: fr_typo(v) for k, v in meta.items()}
    if meta.get("kind") in ("article", "term"):
        body = article_wrap(lang, pid, meta, body)
    if pid == "blog":
        body = body + newsletter_block(lang, pid, "index")
    body = engines_macros(resolve(body, lang), lang)
    body, has_invert = anatomy(body, pid)
    body = key_phrase(body)
    body = split_headline(body)
    body = mark_wins(body)
    body = data_tables(body, lang)
    body = draw_icons(body)
    row_label = {"en": "Sample assets, drag or use the arrow keys", "fr": "Exemples de contenus, faites glisser ou utilisez les flèches"}[lang]
    body = re.sub(r'<div class="sd-row"( data-fan)?>', lambda m: f'<div class="sd-row"{m.group(1) or ""} data-module="rowdrag" data-verb="drag" tabindex="0" role="region" aria-label="{row_label}">', body)
    body = hiw_logs(body, lang, pid)
    if meta.get("kind") == "article" or pid.startswith("teardowns/"):
        body = label_article_heads(body)
    body = dedupe_visual_text(dedupe_labels(body))
    targets = rail_targets(body, pid, meta.get("kind", ""))
    rail = rail_nav(lang, targets)
    if rail:
        for i, (t, _) in enumerate(targets):
            body = re.sub(rf'(<(?:section|h2)\b[^>]*\sid="{re.escape(t)}")', rf'\1 data-section-no="{i + 1:02d}"', body, count=1)
    direction = ""
    band = "" if meta.get("band") == "no" or 'data-cta="post-' in body else cta_band(lang, invert=not has_invert, has_audit=(fr_typo(UI[lang]["audit_cta"]) if lang == "fr" else UI[lang]["audit_cta"]) in body)
    page = f'''<!doctype html>
<html lang="{lang}"{direction}>
<head>
{head(lang, pid, meta, body, critical + visual_css(body, pid), css_v, js_v)}
</head>
<body{' class="has-rail"' if rail else ''}>
{header(lang, pid)}
<main id="main" tabindex="-1">
{art.SPRITE}
<div class="ambient" aria-hidden="true"></div>
{body.strip()}
{art.divider(0) if band else ""}
{band}
</main>
{rail}
{footer(lang, pid)}
{consent_banner(lang)}
{ANALYTICS}
</body>
</html>
'''
    page = tag_ctas(page, pid)
    page = re.sub(r'<(span|div|i) class="(?:card-icon|blog-i|gl-en-ic|fact-ic|finder-ic)[^"]*"(?: [a-z-]+="[^"]*")*>\s*</\1>', "", page)
    page = hoist_styles(page)
    if lang == "fr":
        parts = re.split(r"(<script[\s\S]*?</script>|<style[\s\S]*?</style>)", page)
        page = "".join(x if x.startswith(("<script", "<style")) else re.sub(r">([^<]+)<", lambda m: ">" + fr_typo(m.group(1)) + "<", x) for x in parts)
    return re.sub(r"\n{2,}", "\n", page)


def hoist_styles(page):
    rules = {}

    def cls_for(decl):
        decl = decl.strip().rstrip(";")
        if decl not in rules:
            rules[decl] = "z" + hashlib.md5(decl.encode()).hexdigest()[:6]
        return rules[decl]

    def sub(m):
        tag = m.group(0)
        sm = re.search(r'\sstyle="([^"]*)"', tag)
        if not sm or not sm.group(1).strip():
            return tag
        c = cls_for(html.unescape(sm.group(1)))
        tag = tag[: sm.start()] + tag[sm.end() :]
        cm = re.search(r'\sclass="([^"]*)"', tag)
        if cm:
            return tag[: cm.start()] + f' class="{cm.group(1)} {c}"' + tag[cm.end() :]
        return re.sub(r"^(<[a-zA-Z][\w:-]*)", rf'\1 class="{c}"', tag, count=1)

    head_end = page.find("</head>")
    body = re.sub(r'<[a-zA-Z][\w:-]*\b[^<>]*\sstyle="[^"]*"[^<>]*>', sub, page[head_end:])
    if not rules:
        return page
    css = "".join(f".{c}{{{d}}}" for d, c in rules.items())
    return page[:head_end] + f"<style>{css}</style>" + body


def output_path(lang, pid):
    if pid == "404":
        return OUT / "404.html"
    rel = url(lang, pid).strip("/")
    return OUT / rel / "index.html" if rel else OUT / "index.html"


def feed_link(lang, pid):
    if pid != "blog" and not pid.startswith("blog/"):
        return ""
    title = html.escape(f"Echolith {t_blog_label(lang)}", quote=True)
    return f'<link rel="alternate" type="application/rss+xml" title="{title}" href="{DOMAIN}{url(lang, "blog")}feed.xml">\n'


def t_blog_label(lang):
    return "Blog"


def rfc822(iso):
    return datetime.date.fromisoformat(iso).strftime("%a, %d %b %Y 00:00:00 +0000")


def feed_xml(lang):
    items = []
    for pid, meta, _ in children(lang, "blog"):
        link = abs_url(lang, pid)
        items.append(
            f"<item><title>{html.escape(strip_tags(meta.get('h1', meta['title'])))}</title><link>{link}</link>"
            f'<guid isPermaLink="true">{link}</guid><pubDate>{rfc822(meta["date"])}</pubDate>'
            f"<description>{html.escape(strip_tags(meta.get('summary', meta['description'])))}</description></item>"
        )
    home = abs_url(lang, "blog")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
        f"<title>Echolith {t_blog_label(lang)}</title><link>{home}</link><description>{html.escape(parse_page(source_path(lang, 'blog'))[0]['description'])}</description>"
        f'<language>{lang}</language><atom:link href="{home}feed.xml" rel="self" type="application/rss+xml"/>'
        + "".join(items)
        + "</channel></rss>\n"
    )


def git_lastmod(path):
    try:
        out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], capture_output=True, text=True, cwd=OUT, check=True).stdout.strip()
    except (subprocess.SubprocessError, OSError):
        out = ""
    return out or BUILD_DATE


def sitemap():
    rows = []
    for pid in PAGES:
        for lang in available(pid):
            meta, _ = parse_page(source_path(lang, pid))
            if meta.get("noindex") or pid == "404":
                continue
            if lang not in ACTIVE_LANGS:
                continue
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{abs_url(l, pid)}"/>' for l in alternates(pid))
            if "en" in alternates(pid):
                alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{abs_url("en", pid)}"/>'
            vids = "".join(
                f'<video:video><video:thumbnail_loc>{v["thumbnailUrl"][0]}</video:thumbnail_loc><video:title>{html.escape(v["name"])}</video:title><video:description>{html.escape(v["description"])}</video:description><video:content_loc>{v["contentUrl"]}</video:content_loc><video:duration>{max(1, int(v["duration"][2:-1]))}</video:duration><video:publication_date>{v["uploadDate"]}</video:publication_date></video:video>'
                for v in PAGE_VIDEOS.get((lang, pid), [])
            )
            rows.append(f'<url><loc>{abs_url(lang, pid)}</loc><lastmod>{meta.get("modified") or git_lastmod(source_path(lang, pid))}</lastmod>{alts}{vids}</url>')
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n' + "\n".join(rows) + "\n</urlset>\n"


BLOG_SLUGS = {
    "answer-engine-visibility-guide": "guide-visibilite-moteurs-de-reponse",
    "b2b-linkedin-content-dies": "pourquoi-contenu-linkedin-b2b-meurt",
    "category-creation-ai-search": "creation-de-categorie-recherche-ia",
    "content-audit-ai-retrieval": "audit-contenu-recuperation-ia",
    "entity-first-content-architecture": "architecture-contenu-entite-first",
    "new-b2b-content-stack": "nouvelle-stack-contenu-b2b",
    "one-video-authority-system": "une-video-systeme-autorite",
    "stop-ranking-start-dominating": "arretez-de-ranker-soyez-cite",
}


GLOSSARY_MERGED = {"citation-share": "share-of-model", "entity-consistency": "entity", "zero-click-search": "ai-overviews", "prompt-level-demand": "query-fan-out", "hreflang": "search-engine-optimization", "e-e-a-t": "topical-authority", "knowledge-graph": "entity", "content-decay": "information-gain", "source-authority": "topical-authority", "grounding": "retrieval-augmented-generation"}


def redirects():
    table = {
        "tarifs.html": ("fr", "pricing"),
        "en/index.html": ("en", "home"),
        "en/solutions.html": ("en", "how-it-works"),
        "en/pricing.html": ("en", "pricing"),
        "en/blog.html": ("en", "blog"),
        "en/contact.html": ("en", "contact"),
        "en/login.html": ("en", "login"),
        "free-geo-audit/index.html": ("en", "contact"),
        "fr/free-geo-audit/index.html": ("fr", "contact"),
        "contact_v2.html": ("fr", "contact"),
        "legal/index.html": ("en", "privacy"),
        "compare/kortex-vs-chatgpt/index.html": ("en", "compare/echolith-vs-chatgpt"),
        "compare/kortex-vs-freelance-writer/index.html": ("en", "compare/echolith-vs-freelance-writer"),
        "compare/kortex-vs-in-house-writer/index.html": ("en", "compare/echolith-vs-in-house-writer"),
        "compare/kortex-vs-seo-agency/index.html": ("en", "compare/echolith-vs-seo-agency"),
        "fr/compare/kortex-vs-chatgpt/index.html": ("fr", "compare/echolith-vs-chatgpt"),
        "fr/compare/kortex-vs-freelance-writer/index.html": ("fr", "compare/echolith-vs-freelance-writer"),
        "fr/compare/kortex-vs-in-house-writer/index.html": ("fr", "compare/echolith-vs-in-house-writer"),
        "fr/compare/kortex-vs-seo-agency/index.html": ("fr", "compare/echolith-vs-seo-agency"),
        "fr/legal/index.html": ("fr", "privacy"),
    }
    for old, new in GLOSSARY_MERGED.items():
        table[f"glossary/{old}/index.html"] = ("en", f"glossary/{new}")
        table[f"fr/glossary/{old}/index.html"] = ("fr", f"glossary/{new}")
    for en_slug, fr_slug in BLOG_SLUGS.items():
        table[f"blog-{fr_slug}.html"] = ("fr", f"blog/{en_slug}")
        table[f"blog-{en_slug}.html"] = ("en", f"blog/{en_slug}")
        table[f"en/blog-{en_slug}.html"] = ("en", f"blog/{en_slug}")
    return table


def redirect_page(target_lang, pid, old=""):
    lang, path = target_lang, url(target_lang, pid)
    if not exists(lang, pid):
        lang, path = "en", url("en", pid) if exists("en", pid) else "/"
    full = DOMAIN + path
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>Echolith</title>'
        f'<link rel="canonical" href="{full}"><meta name="robots" content="noindex, follow">'
        f'<meta http-equiv="refresh" content="0; url={path}"></head>'
        f'<body><p><a href="{path}">{full}</a></p>{BILLING_STUB[lang] if pid == "pricing" else ""}</body></html>\n'
    )


BILLING_STUB = {"en": "<p>Prices are in EUR. A USD invoice is available on request. Any VAT or sales tax is shown on the quote.</p>", "fr": "<p>Prix en EUR. Facture en USD sur demande. La TVA ou la taxe applicable figure sur le devis.</p>"}


MOVED_LABEL = {"echo-test": {"en": "The echo test", "fr": "Le test d'écho"}, "how-it-works": {"en": "The method", "fr": "La méthode"}}


def moved_page(lang, pid, old_title):
    path = url(lang, pid)
    full = DOMAIN + path
    text = ({"en": "This page moved to", "fr": "Cette page a déménagé\u202f:"}[lang], MOVED_LABEL[pid][lang])
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>{old_title}</title><link rel="canonical" href="{full}">'
        f'<meta http-equiv="refresh" content="0; url={path}"></head>'
        f'<body><p>{text[0]} <a href="{path}">{text[1]}</a>.</p></body></html>\n'
    )


def llms_txt():
    lines = [
        "# Echolith",
        "",
        "> Echolith is a GEO, SEO and content creation studio based in Fès, Morocco, serving clients worldwide. A client provides one source (a blog post, YouTube video, podcast episode or webinar) and Echolith turns it into 10 to 28 or more assets built to be cited by AI answer engines such as ChatGPT, Perplexity, Gemini, Google AI Overviews and Claude, and ranked by search engines. Expertise is extracted from the client's own content, never invented, and a person reviews everything before publication.",
        "",
        "## Plans",
        "- Etch: €2,500 per month. 1 source per month, 10 assets per source (2 long-form articles, 8 LinkedIn assets), editorial review, monthly citation check, delivery in 5 business days.",
        "- Carve (recommended): €5,500 per month. 1 source per month, 20 to 24 assets per source (4-article cluster, 12 to 16 social assets), schema markup and internal linking, monthly citation check, monthly strategy call, delivery in 5 business days.",
        "- Monolith: from €12,000 per month. 2 or more sources per month, 28 or more assets per source, competitor comparison program (7 or more competitors), citation dashboard, dedicated operator and weekly calls, delivery in 3 to 4 business days.",
        "- Every plan: no setup fees, month to month with 30 days' notice, the client owns 100% of the content. Engines in the monthly citation check: " + ", ".join(ENGINES["engines"]) + ".",
        "- Billing: prices in EUR; a USD invoice is available on request; any VAT or sales tax is shown on the quote.",
        "- Entry offer: AI Citation Audit, €490. 40 buyer questions, a written report and a 90-day plan, credited in full against the first month of a plan.",
        "",
        "Founder: Hamza Bentarhlia. Contact: " + EMAIL + ". Book a strategy call: " + CAL_URL,
        "",
        "## Key pages",
    ]
    for pid in ["home", "how-it-works", "pricing", "audit", "checklist", "echo-test", "proof", "solutions", "b2b", "creators", "ecommerce", "resources", "compare", "glossary", "blog", "about", "contact"]:
        if exists("en", pid):
            meta, _ = parse_page(source_path("en", pid))
            lines.append(f"- [{strip_tags(meta.get('h1', meta['title']))}]({abs_url('en', pid)}): {meta['description']}")
    for hub, label in (("glossary", "Glossary"), ("compare", "Comparisons"), ("blog", "Articles")):
        items = children("en", hub)
        if items:
            lines += ["", f"## {label}"]
            lines += [f"- [{strip_tags(m.get('h1', m['title']))}]({abs_url('en', p)}): {m['description']}" for p, m, _ in items]
    vids = [v for v in MEDIA["videos"] if not v.get("decorative") and v.get("alt_en") and v.get("title")]
    if vids:
        lines += ["", "## Videos (silent screen recordings; the description is the transcript)"]
        lines += [f'- [{v["title"]}]({DOMAIN}/media/video/{v["name"]}-{v["heights"][0]}.h264.mp4): {v["alt_en"]}' for v in vids]
    lines += ["", "## Other languages", f"- French: {DOMAIN}/fr/"] + [""]
    return "\n".join(lines)


def robots_txt():
    bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Google-Extended", "Applebot-Extended", "CCBot"]
    rules = "\n".join(f"User-agent: {b}\nAllow: /\n" for b in bots)
    return f"User-agent: *\nAllow: /\n\n{rules}\nSitemap: {DOMAIN}/sitemap.xml\n"


def main():
    if subprocess.run(["python3", str(OUT / "scripts" / "contrast.py")]).returncode:
        raise SystemExit("contrast check failed, see docs/audit/CONTRAST.md")
    critical = minify_css((SRC / "styles" / "tokens.css").read_text(encoding="utf-8") + (SRC / "styles" / "critical.css").read_text(encoding="utf-8") + (SRC / "styles" / "v2.css").read_text(encoding="utf-8") + (SRC / "styles" / "echolith.css").read_text(encoding="utf-8"))
    site_css = minify_css((SRC / "styles" / "site.css").read_text(encoding="utf-8") + (SRC / "styles" / "v2.css").read_text(encoding="utf-8") + (SRC / "styles" / "echolith.css").read_text(encoding="utf-8"))
    for f in sorted((SRC / "styles" / "v").glob("*.css")):
        VCSS[f.stem] = minify_css(f.read_text(encoding="utf-8"))
    css_out = OUT / "assets" / "css" / "site.css"
    css_out.parent.mkdir(parents=True, exist_ok=True)
    css_out.write_text(site_css, encoding="utf-8")
    js_out = OUT / "assets" / "js" / "site.js"
    js_out.parent.mkdir(parents=True, exist_ok=True)
    js_out.write_text((SRC / "scripts" / "site.js").read_text(encoding="utf-8"), encoding="utf-8")
    for mod in sorted((SRC / "scripts" / "modules").glob("*.js")):
        (OUT / "assets" / "js" / mod.name).write_text(mod.read_text(encoding="utf-8"), encoding="utf-8")
    data_out = OUT / "assets" / "data"
    data_out.mkdir(parents=True, exist_ok=True)
    for _l in ("en", "fr"):
        (data_out / f"blog-index-{_l}.json").write_text(blog_index_json(_l), encoding="utf-8")
    (data_out / "demo.json").write_text(json.dumps(DEMO, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    css_v, js_v = asset_version(css_out), asset_version(js_out)
    built = 0
    for pid in PAGES:
        for lang in available(pid):
            target = output_path(lang, pid)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(render(lang, pid, critical, css_v, js_v), encoding="utf-8")
            built += 1
    for old, (lang, pid) in redirects().items():
        target = OUT / old
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(redirect_page(lang, pid, old), encoding="utf-8")
    for lang in LANGS:
        target = OUT / url(lang, "home").lstrip("/") / "stone" / "index.html"
        target.write_text(moved_page(lang, "echo-test", "Echolith"), encoding="utf-8")
        target = OUT / url(lang, "home").lstrip("/") / "how-it-works" / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(moved_page(lang, "how-it-works", "Echolith"), encoding="utf-8")
    (OUT / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
    for lang in LANGS:
        feed_path = OUT / url(lang, "blog").lstrip("/") / "feed.xml"
        feed_path.write_text(feed_xml(lang), encoding="utf-8")
    (OUT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    (OUT / "llms.txt").write_text(llms_txt(), encoding="utf-8")
    (OUT / "robots.txt").write_text(robots_txt(), encoding="utf-8")
    print(f"built {built} pages")


if __name__ == "__main__":
    main()
