#!/usr/bin/env python3
"""24Atlas : genere index.html et montres/*.html a partir de montres.json.

Ajouter une montre : deposer ses photos dans images/, ajouter une fiche dans
montres.json, puis lancer  python3 build.py
Marquer une montre vendue : "vendue": true
"""
import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
BASE = "https://24atlas-store.github.io/24atlas-store/"  # adresse publique du site, avec / final
WA = "447821379031"
MONTRES = json.loads((ROOT / "montres.json").read_text(encoding="utf-8"))
DISPO = [m for m in MONTRES if not m.get("vendue")]
VENDUES = [m for m in MONTRES if m.get("vendue")]

e = html.escape


def prix(n):
    return f"{n:,}".replace(",", "\u202f") + "\u00a0DT"


def wa(texte):
    return f"https://wa.me/{WA}?text={quote(texte)}"


def nom(m):
    return f"{m['marque']} {m['modele']}"


def page(titre, desc, og, url, corps, racine=""):
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="claude:search" content="{e(desc)}">
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE}{url}">
<meta property="og:image" content="{BASE}images/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{racine}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Saira+Semi+Condensed:wght@500;600&display=swap">
<link rel="stylesheet" href="{racine}style.css">
</head>
<body>
<header class="top">
  <a class="logo" href="{racine}index.html">24Atlas</a>
  <nav aria-label="Navigation principale">
    <a href="{racine}index.html#montres">Montres</a>
    <a href="{racine}index.html#vendre">Vendre</a>
    <a href="{racine}index.html#questions">Questions</a>
  </nav>
</header>
{corps}
<footer>
  <div class="in">
    <div>
      <p class="logo">24Atlas</p>
      <p>Fondé à Tunis par un collectionneur, pour les collectionneurs.</p>
    </div>
    <ul>
      <li><a href="https://wa.me/{WA}">WhatsApp : +44 7821 379031</a></li>
      <li><a href="https://www.instagram.com/24atlas">Instagram</a></li>
      <li><a href="https://www.facebook.com/Athlas24">Facebook</a></li>
      <li><a href="https://www.tiktok.com/@24atlas">TikTok</a></li>
    </ul>
    <p class="note">24Atlas est un vendeur indépendant de montres d'occasion, sans lien avec les marques présentées. Les noms de marques appartiennent à leurs propriétaires.</p>
  </div>
</footer>
<script src="{racine}site.js"></script>
</body>
</html>
"""


def carte(m):
    faits = [m["diametre"] and f"{str(m['diametre']).replace('.', ',')} mm", f"Réserve {m['reserve']}", m["etat_court"]]
    return f"""<li><a href="montres/{m['id']}.html">
      <span class="ph"><img src="images/{m['photos'][0]}" alt="{e(nom(m))}, vue de face" width="598" height="698" loading="lazy"></span>
      <span class="nm"><b>{e(m['marque'])}</b> {e(m['modele'])}</span>
      <span class="px">{prix(m['prix'])}</span>
      <span class="ft">{''.join(f'<span>{e(f)}</span>' for f in faits if f)}</span>
    </a></li>"""


FAQ = [
    ("Puis-je faire une offre ?", "Oui, toute offre raisonnable est étudiée. Ouvrez la fiche de la montre, indiquez votre prix et envoyez-le sur WhatsApp."),
    ("Comment acheter une montre ?", "Choisissez une montre et écrivez-nous sur WhatsApp. Nous confirmons qu'elle est disponible, puis nous convenons ensemble du prix et de la remise."),
    ("Puis-je voir la montre avant d'acheter ?", "Oui. Quand c'est possible, nous organisons un rendez-vous pour que vous puissiez l'examiner vous-même."),
    ("Les montres sont-elles neuves ?", "Non, ce sont des montres d'occasion. Chaque fiche décrit l'état de la pièce et ses traces d'usage visibles."),
    ("Quels moyens de paiement acceptez-vous ?", "Le mode de paiement se décide avec vous sur WhatsApp au moment de l'achat."),
    ("Puis-je recevoir d'autres photos ou une vidéo ?", "Bien sûr. Demandez-les sur WhatsApp en indiquant la montre qui vous intéresse."),
]


def accueil():
    rack = "".join(
        f'<a href="montres/{m["id"]}.html" aria-label="{e(nom(m))}, {prix(m["prix"])}"><img src="images/{m["photos"][0]}" alt="" width="598" height="698"></a>'
        for m in DISPO if m.get("detouree", True))
    vendues = "".join(
        f'<li><img src="images/{m["photos"][0]}" alt="" width="598" height="698" loading="lazy"><span><b>{e(m["marque"])}</b> {e(m["modele"])}</span></li>'
        for m in VENDUES)
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in FAQ)
    corps = f"""<main>
<section class="hero">
  <div class="in">
    <h1>Montres automatiques suisses d'occasion</h1>
    <p>Des pièces authentiques, contrôlées une par une à Tunis. Le prix se discute sur WhatsApp.</p>
  </div>
  <div class="rack">{rack}</div>
</section>

<section id="montres" class="in">
  <h2>{len(DISPO)} montres disponibles</h2>
  <ul class="grid">{''.join(carte(m) for m in DISPO)}</ul>
</section>

<section id="vendre" class="sell">
  <div class="in two">
    <div>
      <h2>Vendez-nous votre montre</h2>
      <p>Décrivez votre automatique et indiquez le prix que vous en attendez. Le message s'ouvre dans WhatsApp, il ne vous reste qu'à joindre vos photos : cadran, fond du boîtier, bracelet et papiers.</p>
    </div>
    <form id="f-vendre">
      <label for="v-montre">Marque et modèle</label>
      <input id="v-montre" autocomplete="off" placeholder="Ex. Longines HydroConquest">
      <label for="v-etat">État</label>
      <select id="v-etat"><option>Comme neuve</option><option>Très bon état</option><option selected>Bon état</option><option>À réviser</option></select>
      <label for="v-papiers">Boîte et papiers</label>
      <select id="v-papiers"><option>Boîte et papiers</option><option>Boîte seule</option><option>Papiers seuls</option><option selected>Aucun des deux</option></select>
      <label for="v-prix">Prix souhaité, en DT</label>
      <input id="v-prix" inputmode="numeric" autocomplete="off" placeholder="Ex. 1500">
      <a class="btn" id="v-envoi" href="{wa('Bonjour 24Atlas, je souhaite vendre une montre.')}">Proposer ma montre sur WhatsApp</a>
    </form>
  </div>
</section>

<section class="in sold">
  <h2>Déjà vendues</h2>
  <ul>{vendues}</ul>
</section>

<section id="questions" class="in faq">
  <h2>Questions fréquentes</h2>
  <div>{faq}</div>
</section>
</main>"""
    return page("24Atlas, montres automatiques suisses d'occasion à Tunis",
                "Boutique de montres automatiques suisses d'occasion à Tunis. Fiches détaillées, prix négociables, achat et vente sur WhatsApp.",
                "og-accueil.jpg", "", corps)


def fiche(m):
    n = nom(m)
    lien = f"{BASE}montres/{m['id']}.html"
    vues = "".join(
        f'<img src="../images/{p}" alt="{e(n)}, photo {i + 1}" width="598" height="698">'
        for i, p in enumerate(m["photos"]))
    specs = "".join(
        f"<h3>{e(t)}</h3><dl>" + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in lignes) + "</dl>"
        for t, lignes in m["specs"])
    if m.get("vendue"):
        achat = f'<p class="px">Vendue</p><a class="btn" href="{wa(f"Bonjour 24Atlas, je cherche une montre comme la {n}.")}">En chercher une semblable</a>'
    else:
        achat = f"""<p class="px">{prix(m['prix'])}</p>
      <a class="btn" href="{wa(f'Bonjour 24Atlas, la {n} à {prix(m["prix"])} est-elle disponible ? {lien}')}">Acheter sur WhatsApp</a>
      <form class="offre" data-montre="{e(n)}" data-prix="{prix(m['prix'])}" data-lien="{lien}">
        <label for="o-prix">Votre offre, en DT</label>
        <div><input id="o-prix" inputmode="numeric" autocomplete="off" placeholder="Votre prix">
        <a class="btn alt" id="o-envoi" href="{wa(f'Bonjour 24Atlas, je souhaite faire une offre pour la {n}. {lien}')}">Envoyer mon offre</a></div>
      </form>"""
    reel = ""
    if m.get("diametre") and m.get("boitier_px"):
        reel = f"""<section class="reel" data-mm="{m['diametre']}" data-px="{m['boitier_px']}">
  <div class="in two">
    <div>
      <h2>La voir en taille réelle</h2>
      <p>Posez le petit côté d'une carte au format bancaire sur le rectangle, puis réglez le curseur jusqu'à ce que les largeurs correspondent. La montre s'affiche alors à sa taille réelle, boîtier de {str(m['diametre']).replace('.', ',')} mm.</p>
      <label for="r-zoom">Réglage de l'écran</label>
      <input type="range" id="r-zoom" min="3" max="9" step="0.02" value="6">
      <div class="etalon" aria-hidden="true">Petit côté de la carte</div>
    </div>
    <div class="vraie"><img src="../images/{m['photos'][0]}" alt="{e(n)} en taille réelle"></div>
  </div>
</section>"""
    autres = "".join(carte(x).replace('href="montres/', 'href="').replace('src="images/', 'src="../images/') for x in DISPO if x is not m)
    corps = f"""<main>
<section class="fiche">
  <div class="in two">
    <div class="vues">{vues}</div>
    <div class="buy">
      <h1><span>{e(m['marque'])}</span> {e(m['modele'])}</h1>
      <p>{e(m['intro'])}</p>
      {achat}
    </div>
  </div>
</section>
<section class="in two det">
  <div>
    <h2>État</h2>
    <p>{e(m['etat'])}</p>
    <p><a href="{wa(f'Bonjour 24Atlas, pouvez-vous m’envoyer d’autres photos ou une vidéo de la {n} ? {lien}')}">Demander d'autres photos ou une vidéo</a></p>
  </div>
  <div class="specs"><h2>Caractéristiques</h2>{specs}</div>
</section>
{reel}
<section class="in">
  <h2>Les autres montres</h2>
  <ul class="grid">{autres}</ul>
</section>
</main>"""
    p = "Vendue" if m.get("vendue") else f"{prix(m['prix'])}, prix négociable"
    return page(f"{n} d'occasion | 24Atlas", f"{n} automatique d'occasion à Tunis. {p}. {m['etat_court']}. Achat sur WhatsApp.",
                m["og"], f"montres/{m['id']}.html", corps, "../")


(ROOT / "index.html").write_text(accueil(), encoding="utf-8")
(ROOT / "montres").mkdir(exist_ok=True)
for m in DISPO:
    (ROOT / "montres" / f"{m['id']}.html").write_text(fiche(m), encoding="utf-8")
print(len(DISPO), "fiches,", len(VENDUES), "vendues")
