from .kit import T, ENGINES as ALL_ENGINES

STAGES = [
    ("Extract", "Extraire", "Agents transcribe the source and pull out every claim, number, example and question.", "Des agents transcrivent la source et en tirent chaque affirmation, chiffre, exemple et question."),
    ("Structure", "Structurer", "The pieces are sorted into one brief: what you believe, what you can prove, what buyers ask.", "Les éléments sont rangés dans un seul brief : ce que vous pensez, ce que vous prouvez, ce que les acheteurs demandent."),
    ("Produce", "Produire", "Each piece goes where it works best: an article, a FAQ page, a comparison, posts, a newsletter.", "Chaque élément va là où il sert le mieux : article, page FAQ, comparatif, posts, newsletter."),
    ("Review", "Relire", "An editor checks every claim against the source. You approve before anything ships.", "Un éditeur vérifie chaque affirmation contre la source. Vous validez avant toute publication."),
    ("Measure", "Mesurer", "Each month we ask AI engines your buyers' questions and log where you are cited.", "Chaque mois, nous posons aux moteurs d'IA les questions de vos acheteurs et notons où vous êtes cité."),
]
FRAGS = [(0, 128, 250, 0), (1, 186, 238, 0), (2, 236, 262, 1), (2, 150, 300, 1), (0, 214, 318, 2), (3, 248, 300, 2), (1, 132, 340, 3), (3, 196, 352, 3), (2, 168, 278, 4), (0, 238, 344, 4)]
LINKS = [(0, 0), (1, 1), (1, 3), (2, 0), (2, 2), (4, 1)]


def story(lang):
    fr = lang == "fr"
    tile_y = [110 + k * 82 for k in range(5)]
    eng_y = [130 + k * (360 // max(len(ALL_ENGINES) - 1, 1)) for k in range(len(ALL_ENGINES))]
    crack = '<path class="sy-crack" pathLength="1" d="M130 250l40 22 18-10 30 34 34-6M150 330l26-20 40 8 28-26"/>'
    stone = (
        '<g class="sy-stone"><path class="sy-slab" d="M80 236c6-30 48-44 92-44 54 0 104 10 116 38 10 24 8 70-4 96-12 28-58 40-112 40-50 0-86-12-94-40-8-26-4-60 2-90z"/>'
        + crack + "</g>"
    )
    frags = []
    for i, (k, sx, sy, tile) in enumerate(FRAGS):
        gx, gy = 362 + (i % 2) * 104, 140 + (i // 2) * 64
        ax, ay = 640, tile_y[tile] + 29
        frags.append(
            f'<g class="sy-frag sy-k{k}" style="--sx:{sx - 40}px;--sy:{sy - 16}px;--gx:{gx}px;--gy:{gy}px;--ax:{ax - 40}px;--ay:{ay - 16}px;--i:{i}">'
            f'<rect width="88" height="32" rx="8"/></g>'
        )
    tiles = "".join(
        f'<g class="sy-tile" style="--k:{k}" transform="translate(600 {y})"><rect width="176" height="58" rx="12"/>'
        f'<path class="sy-check" pathLength="1" d="M146 26l7 7 12-14"/></g>'
        for k, y in enumerate(tile_y)
    )
    engines = "".join(
        f'<g class="sy-eng" style="--k:{k}" transform="translate(900 {y})"><circle r="26"/></g>' for k, y in enumerate(eng_y)
    )
    links = "".join(
        f'<path class="sy-link" pathLength="1" style="--k:{n}" d="M776 {tile_y[t] + 29}C830 {tile_y[t] + 29} 830 {eng_y[e]} 874 {eng_y[e]}"/>' for n, (t, e) in enumerate(LINKS)
    )
    svg = (
        f'<svg class="sy-svg" viewBox="0 0 1000 560" aria-hidden="true" focusable="false">{stone}{tiles}{links}{engines}{"".join(frags)}</svg>'
    )
    steps = "".join(
        f'<li class="sy-step" style="--k:{k}"><b>{s[1] if fr else s[0]}</b><span class="sy-d">{s[3] if fr else s[2]}</span></li>'
        for k, s in enumerate(STAGES)
    )
    cap = T(lang, "One source becomes five kinds of asset, reviewed by a person and measured in AI engines.", "Une source devient cinq types de contenus, relus par une personne et mesurés dans les moteurs d'IA.", "")
    return (
        f'<figure class="story" data-module="story"><div class="story-track"><div class="story-stage">'
        f'<div class="story-bar" aria-hidden="true"><i></i></div>{svg}<ol class="story-steps">{steps}</ol></div></div>'
        f'<figcaption id="sy-cap">{cap}</figcaption></figure>'
    )


VISUALS = {"hiw-story": story}
