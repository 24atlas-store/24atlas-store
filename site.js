{
const WA = 'https://wa.me/447821379031?text=';
const $ = id => document.getElementById(id);
const chiffres = v => v.replace(/[^\d]/g, '');

// Offre sur une fiche : le lien WhatsApp suit le prix saisi
const offre = document.querySelector('.offre');
if (offre) {
  const { montre, prix, lien } = offre.dataset;
  const maj = () => {
    const n = chiffres($('o-prix').value);
    $('o-envoi').href = WA + encodeURIComponent(n
      ? `Bonjour 24Atlas, je vous propose ${n} DT pour cet article : ${montre}, affiché à ${prix}. ${lien}`
      : `Bonjour 24Atlas, je souhaite faire une offre : ${montre}. ${lien}`);
  };
  offre.addEventListener('input', maj);
  offre.addEventListener('submit', e => { e.preventDefault(); $('o-envoi').click(); });
  maj();
}

// Formulaire de vente
const vendre = $('f-vendre');
if (vendre) {
  const maj = () => {
    const n = chiffres($('v-prix').value);
    const lignes = ['Bonjour 24Atlas, je souhaite vendre ma montre.',
      'Montre : ' + ($('v-montre').value.trim() || 'à préciser'),
      'État : ' + $('v-etat').value,
      'Boîte et papiers : ' + $('v-papiers').value,
      'Prix souhaité : ' + (n ? n + ' DT' : 'à discuter')];
    $('v-envoi').href = WA + encodeURIComponent(lignes.join('\n'));
  };
  vendre.addEventListener('input', maj);
  vendre.addEventListener('submit', e => { e.preventDefault(); $('v-envoi').click(); });
  maj();
}

// Taille réelle : une carte bancaire mesure 53,98 mm sur son petit côté
const reel = document.querySelector('.reel');
if (reel) {
  const zoom = $('r-zoom'), img = reel.querySelector('.vraie img'), carte = reel.querySelector('.etalon');
  const { mm, px } = reel.dataset;
  const maj = () => {
    const k = +zoom.value;
    carte.style.width = 53.98 * k + 'px';
    img.style.width = 598 / px * mm * k + 'px';
  };
  let garde = null;
  try { garde = localStorage.getItem('24atlas-echelle'); } catch {}
  zoom.value = garde || (matchMedia('(pointer:coarse)').matches ? 6 : 3.8);
  zoom.addEventListener('input', () => { maj(); try { localStorage.setItem('24atlas-echelle', zoom.value); } catch {} });
  maj();
}

// Galerie : les vignettes pilotent le defilement, et inversement
const vues = document.querySelector('.vues');
if (vues) {
  const vg = [...document.querySelectorAll('.vign button')];
  let actif = -1;
  const marque = () => {
    const i = Math.round(vues.scrollLeft / vues.clientWidth);
    if (i === actif) return;
    actif = i;
    vg.forEach((b, j) => b.setAttribute('aria-current', j === i));
    const b = vg[i], r = b.parentElement;
    r.scrollTo({ left: b.offsetLeft - r.offsetLeft - r.clientWidth / 2 + 32 });
  };
  const va = i => vues.scrollTo({ left: i * vues.clientWidth, behavior: 'smooth' });
  vg.forEach((b, i) => b.addEventListener('click', () => va(i)));
  vues.addEventListener('scroll', marque, { passive: true });
  vues.addEventListener('keydown', e => {
    const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (d) { e.preventDefault(); va(Math.max(0, Math.min(vg.length - 1, actif + d))); }
  });
  marque();
}

// Couverture : la trotteuse fait un tour a 8 battements par seconde (28 800 alternances/h)
// et decouvre la montre suivante. La lunette avance d'un cran a chaque changement.
const hero = document.querySelector('.hero');
if (hero && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
  const plans = [...hero.querySelectorAll('.plan')], cap = hero.querySelector('.cap'), pause = hero.querySelector('.pause');
  const REPOS = 3600, TOUR = 3000, BAT = 1000 / 8;
  let n = 0, t0 = null, phase = 'repos', arret = false, visible = true, crans = 0;
  const doux = x => x < .5 ? 4 * x * x * x : 1 - ((-2 * x + 2) ** 3) / 2;
  const pas = t => {
    requestAnimationFrame(pas);
    if (arret || !visible) { t0 = null; return; }
    t0 ??= t - (pas.ecoule || 0);
    const dt = pas.ecoule = t - t0;
    if (phase === 'repos' && dt > REPOS) {
      const s = plans[(n + 1) % plans.length];
      if (!s.querySelector('.mt').complete) return;
      hero.style.setProperty('--w', '0deg');
      s.classList.add('vient'); hero.classList.add('balaie');
      phase = 'tour'; t0 = t; pas.ecoule = 0;
    } else if (phase === 'tour') {
      // chaque battement est un petit saut, comme sur un vrai mouvement
      const b = Math.floor(dt / BAT), f = Math.min(1, (dt % BAT) / 55);
      const p = Math.min(1, doux(Math.min(1, b * BAT / TOUR)) * (1 - f) + doux(Math.min(1, (b + 1) * BAT / TOUR)) * f);
      hero.style.setProperty('--w', p * 360 + 'deg');
      hero.style.setProperty('--r', (crans + p) * 60 + 'deg');
      if (dt >= TOUR + BAT) {
        plans[n].classList.remove('vu');
        n = (n + 1) % plans.length; crans++;
        plans[n].classList.remove('vient'); plans[n].classList.add('vu');
        hero.classList.remove('balaie');
        phase = 'repos'; t0 = t; pas.ecoule = 0;
      } else if (p > .5) {
        const d = plans[(n + 1) % plans.length].dataset;
        if (cap.getAttribute('href') !== d.lien || cap.firstChild.textContent !== d.nom) {
          cap.href = d.lien; cap.children[0].textContent = d.nom; cap.children[1].textContent = d.prix;
        }
      }
    }
  };
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(hero);
  pause.addEventListener('click', () => {
    arret = !arret;
    pause.setAttribute('aria-pressed', arret);
    pause.textContent = arret ? "Relancer l'animation" : 'Mettre en pause';
  });
  requestAnimationFrame(pas);
}
}
