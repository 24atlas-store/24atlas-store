#!/usr/bin/env python3
"""24Atlas : genere index.html, montres/*.html et accessoires/*.html depuis montres.json.

Ajouter un article : deposer ses photos dans images/, ajouter une fiche dans
montres.json, puis lancer  python3 build.py
Article vendu : "vendue": true        Accessoire : "accessoire": true
"""
import html
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
BASE = "https://24atlas-store.github.io/24atlas-store/"  # adresse publique, avec / final
WA = "447821379031"
V = "2"  # a augmenter quand style.css ou site.js change
TOUT = json.loads((ROOT / "montres.json").read_text(encoding="utf-8"))
MONTRES = [m for m in TOUT if not m.get("accessoire")]
ACCESS = [m for m in TOUT if m.get("accessoire")]
DISPO = [m for m in MONTRES if not m.get("vendue")]
VENDUES = [m for m in MONTRES if m.get("vendue")]

e = html.escape


def prix(n):
    return f"{n:,}".replace(",", "\u202f") + "\u00a0DT"


def mm(d):
    return f"{str(d).replace('.', ',')}\u00a0mm"


def wa(texte):
    return f"https://wa.me/{WA}?text={quote(texte, safe='')}"


def nom(m):
    return f"{m['marque']} {m['modele']}"


def chemin(m):
    return f"{'accessoires' if m.get('accessoire') else 'montres'}/{m['id']}.html"


def page(titre, desc, og, url, corps, racine="", bulle="Bonjour 24Atlas, j'ai une question.", classe=""):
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
<meta name="theme-color" content="#000000">
<link rel="icon" href="{racine}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600&family=Saira+Semi+Condensed:wght@500;600&display=swap">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/fontawesome.min.css">
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/brands.min.css">
<link rel="stylesheet" href="{racine}style.css?v={V}">
</head>
<body class="{classe}">
<header class="top">
  <a class="logo" href="{racine}index.html"><img src="{racine}images/logo.png" alt="" width="252" height="284">24Atlas</a>
  <nav aria-label="Navigation principale">
    <a href="{racine}index.html#montres">Montres</a>
    <a href="{racine}index.html#accessoires">Accessoires</a>
    <a href="{racine}index.html#vendre">Vendre</a>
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
<a class="bulle" href="{wa(bulle)}" aria-label="Nous écrire sur WhatsApp"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i></a>
<script src="{racine}site.js?v={V}"></script>
</body>
</html>
"""


def carte(m, racine=""):
    faits = [m["diametre"] and mm(m["diametre"]), m["reserve"] and f"Réserve {m['reserve']}", m["etat_court"]]
    vendu = m.get("vendue")
    return f"""<li{' class="vd"' if vendu else ''}><a href="{racine}{chemin(m)}">
      <span class="ph"><img src="{racine}images/{m['photos'][0]}" alt="{e(nom(m))}" width="598" height="698" loading="lazy"></span>
      <span class="nm"><b>{e(m['marque'])}</b> {e(m['modele'])}</span>
      <span class="px">{'Vendu' + ('' if m.get('accessoire') else 'e') if vendu else prix(m['prix'])}</span>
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


def lunette():
    """Lunette graduee de la couverture, dessinee dans la couleur du plan."""
    traits = "".join(
        f'<path d="M0-{492 if i % 5 else 496}V-{474 if i % 5 else 456}" transform="rotate({i * 6})" stroke-width="{3 if i % 5 else 8}"/>'
        for i in range(60) if i)
    chiffres = "".join(
        f'<text transform="rotate({n * 6}) translate(0 -390)" text-anchor="middle">{n}</text>' for n in (10, 20, 30, 40, 50))
    return f"""<svg class="lun" viewBox="-500 -500 1000 1000" aria-hidden="true"><g stroke="currentColor" fill="currentColor">{traits}<path d="M0-446L-26-494H26Z" stroke="none"/><g stroke="none">{chiffres}</g></g></svg>"""


def couverture():
    """Plans alternes noir / blanc ; site.js fait passer la trotteuse de l'un a l'autre."""
    plans = [(m["photos"][0], m.get("fond", "noir"), nom(m), prix(m["prix"]), chemin(m), "") for m in DISPO]
    plans.insert(3, plans.pop(3))
    mvt = next((m for m in DISPO if m["id"] == "alpina-startimer"), None)
    if mvt and len(DISPO) % 2:
        plans.append(("mouvement-alpina.webp", "blanc", "Mouvement automatique Alpina AL-525", "À voir au fond du boîtier", chemin(mvt), " rond"))
    lun = lunette()
    out = "".join(
        f'<div class="plan {f}{" vu" if i == 0 else ""}" data-nom="{e(n)}" data-prix="{e(p)}" data-lien="{l}">{lun}<img class="mt{r}" src="images/{im}" alt="" width="598" height="{620 if r else 698}"></div>'
        for i, (im, f, n, p, l, r) in enumerate(plans))
    n, p, l = plans[0][2:5]
    return f"""<section class="hero" aria-label="Couverture">
  <div class="plans" aria-hidden="true">{out}<div class="aig"></div></div>
  <div class="mots">
    <h1>Montres automatiques suisses d'occasion</h1>
    <p>Des pièces authentiques, contrôlées une par une à Tunis. Le prix se discute sur WhatsApp.</p>
    <a class="cap" href="{l}"><b>{e(n)}</b> <span>{e(p)}</span></a>
    <button type="button" class="pause" aria-pressed="false">Mettre en pause</button>
  </div>
</section>"""


def accueil():
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in FAQ)
    corps = f"""<main>
{couverture()}

<section id="montres">
  <h2 class="in">{len(DISPO)} montres disponibles</h2>
  <ul class="damier">{''.join(carte(m) for m in DISPO)}
    <li class="offre-l"><a href="#vendre"><span>Vous vendez une automatique ? Proposez-la-nous.</span></a></li></ul>
</section>

<section id="accessoires" class="in">
  <h2>Accessoires et pièces</h2>
  <ul class="grid">{''.join(carte(m) for m in ACCESS)}</ul>
</section>

<section id="vendre" class="noir">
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

<section class="in">
  <h2>Déjà vendues</h2>
  <ul class="grid">{''.join(carte(m) for m in VENDUES)}</ul>
</section>

<section id="questions" class="in faq">
  <h2>Questions fréquentes</h2>
  <div>{faq}</div>
</section>
</main>"""
    return page("24Atlas, montres automatiques suisses d'occasion à Tunis",
                "Boutique de montres automatiques suisses d'occasion et d'accessoires à Tunis, en noir et blanc. Fiches détaillées, prix négociables, achat et vente sur WhatsApp.",
                "og-accueil.jpg", "", corps, classe="accueil")


def fiche(m):
    n, acc, vendu = nom(m), m.get("accessoire"), m.get("vendue")
    lien = BASE + chemin(m)
    vues = "".join(f'<img id="v{i}" src="../images/{p}" alt="{e(n)}, photo {i + 1} sur {len(m["photos"])}" width="960" height="1120"{"" if i < 2 else " loading=lazy"}>'
                   for i, p in enumerate(m["photos"]))
    vign = "".join(f'<button type="button" aria-label="Photo {i + 1}"><img src="../images/{p}" alt="" width="96" height="112" loading="lazy"></button>'
                   for i, p in enumerate(m["photos"]))
    specs = "".join(
        f"<h3>{e(t)}</h3><dl>" + "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in lignes) + "</dl>"
        for t, lignes in m["specs"])
    if vendu:
        achat = f"""<p class="px">{'Vendu' if acc else 'Vendue'}</p><p>Prix affiché : {prix(m['prix'])}.</p>
      <a class="btn" href="{wa(f'Bonjour 24Atlas, je cherche un article comme celui-ci : {n}. {lien}')}">En chercher un{'' if acc else 'e'} semblable</a>"""
    else:
        achat = f"""<p class="px">{prix(m['prix'])}</p>
      <a class="btn" href="{wa(f'Bonjour 24Atlas, cet article est-il disponible ? {n}, {prix(m["prix"])}. {lien}')}">Acheter sur WhatsApp</a>
      <form class="offre" data-montre="{e(n)}" data-prix="{prix(m['prix'])}" data-lien="{lien}">
        <label for="o-prix">Votre offre, en DT</label>
        <div><input id="o-prix" inputmode="numeric" autocomplete="off" placeholder="Votre prix">
        <a class="btn alt" id="o-envoi" href="{wa(f'Bonjour 24Atlas, je souhaite faire une offre : {n}. {lien}')}">Envoyer mon offre</a></div>
      </form>"""
    reel = ""
    if m.get("diametre") and m.get("boitier_px"):
        reel = f"""<section class="reel noir" data-mm="{m['diametre']}" data-px="{m['boitier_px']}">
  <div class="in two">
    <div>
      <h2>La voir en taille réelle</h2>
      <p>Posez le petit côté d'une carte au format bancaire sur le rectangle, puis réglez le curseur jusqu'à ce que les largeurs correspondent. La montre s'affiche alors à sa taille réelle, boîtier de {mm(m['diametre'])}.</p>
      <label for="r-zoom">Réglage de l'écran</label>
      <input type="range" id="r-zoom" min="3" max="9" step="0.02" value="6">
      <div class="etalon" aria-hidden="true">Petit côté de la carte</div>
    </div>
    <div class="vraie"><img src="../images/{m['photos'][0]}" alt="{e(n)} en taille réelle"></div>
  </div>
</section>"""
    autres = "".join(carte(x, "../") for x in DISPO if x is not m)
    corps = f"""<main>
<section class="fiche">
  <div class="in two">
    <div class="gal">
      <div class="vues" tabindex="0" aria-label="Photos">{vues}</div>
      <div class="vign">{vign}</div>
    </div>
    <div class="buy">
      <h1><span>{e(m['marque'])}</span> {e(m['modele'])}</h1>
      <p>{e(m['intro'])}</p>
      {achat}
      <h2>État</h2>
      <p>{e(m['etat'])}</p>
      <p><a href="{wa(f'Bonjour 24Atlas, pouvez-vous m’envoyer d’autres photos ou une vidéo ? {n}. {lien}')}">Demander d'autres photos ou une vidéo</a></p>
    </div>
  </div>
</section>
<section class="in specs"><h2>Caractéristiques</h2><div class="cols">{specs}</div></section>
{reel}
<section class="in">
  <h2>{'Les montres disponibles' if acc or vendu else 'Les autres montres'}</h2>
  <ul class="grid">{autres}</ul>
</section>
</main>"""
    p = ("Vendu" if acc else "Vendue") if vendu else f"{prix(m['prix'])}, prix négociable"
    return page(f"{n} d'occasion | 24Atlas",
                f"{n}{'' if acc else ' automatique'} d'occasion à Tunis. {p}. {m['etat_court']}. Photos et caractéristiques, échange sur WhatsApp.",
                m["og"], chemin(m), corps, "../", f"Bonjour 24Atlas, j'ai une question : {n}. {lien}")


for d in ("montres", "accessoires"):
    (ROOT / d).mkdir(exist_ok=True)
    for f in (ROOT / d).glob("*.html"):
        f.unlink()
(ROOT / "index.html").write_text(accueil(), encoding="utf-8")
for m in TOUT:
    (ROOT / chemin(m)).write_text(fiche(m), encoding="utf-8")
print(len(DISPO), "montres,", len(VENDUES), "vendues,", len(ACCESS), "accessoires")
