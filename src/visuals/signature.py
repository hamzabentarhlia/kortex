from .kit import T

SLOTS = [
    ("article", "Article", "Article", "A long-form piece built on the claims, numbers and examples in the video.", "Un article de fond construit sur les affirmations, chiffres et exemples de la vidéo."),
    ("faq", "FAQ block", "Bloc FAQ", "The questions your buyers ask, each answered in its first two lines.", "Les questions de vos acheteurs, chacune avec sa réponse dans les deux premières lignes."),
    ("post", "LinkedIn post", "Post LinkedIn", "One opinion from the video, written to stand alone in a feed.", "Une prise de position tirée de la vidéo, écrite pour tenir seule dans un fil."),
    ("schema", "Schema blocks", "Blocs schema", "Article, FAQPage and Person markup, so engines read who said what.", "Balisage Article, FAQPage et Person, pour que les moteurs lisent qui a dit quoi."),
]


def signature(lang):
    fr = lang == "fr"
    slots = "".join(
        f'<li class="sig-slot sig-{k}" style="--s:{0.12 + i * 0.17:.2f}"><span class="sig-shard" aria-hidden="true"></span><b>{fr_name if fr else en_name}</b><span>{fr_d if fr else en_d}</span></li>'
        for i, (k, en_name, fr_name, en_d, fr_d) in enumerate(SLOTS)
    )
    frame = '<div class="sig-frame" aria-hidden="true"><span class="sig-play"></span><span class="sig-scrub"></span></div>'
    cap = T(lang, "On the Monolith plan, one video becomes 28 or more assets. Four kinds are shown here.", "Avec l'offre Monolithe, une vidéo devient 28 contenus ou plus. Quatre types sont montrés ici.", "")
    return (
        f'<figure class="sig" data-scrub="pin"><div class="sig-track"><div class="sig-stage">{frame}'
        f'<ol class="sig-slots">{slots}</ol></div></div><figcaption>{cap}</figcaption></figure>'
    )


VISUALS = {"home-signature": signature}
