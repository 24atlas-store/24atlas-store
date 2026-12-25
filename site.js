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
      ? `Bonjour 24Atlas, je vous propose ${n} DT pour la ${montre} (affichée à ${prix}). ${lien}`
      : `Bonjour 24Atlas, je souhaite faire une offre pour la ${montre}. ${lien}`);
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
}
