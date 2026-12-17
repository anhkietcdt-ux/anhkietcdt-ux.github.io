(() => {
  const T = window.TRAVEL || [], box = document.getElementById('map');
  if (!box || !window.L) return;
  const map = L.map(box, { scrollWheelZoom: false, zoomControl: true }).setView([16.2, 106.5], 5);
  L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
    maxZoom: 19, subdomains: 'abcd',
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>'
  }).addTo(map);
  box.addEventListener('click', () => map.scrollWheelZoom.enable(), { once: true });
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const groups = [], all = [];
  T.forEach((t, ti) => {
    const g = L.featureGroup().addTo(map), pts = [];
    t.places.forEach((p, k) => {
      const ll = [p.lat, p.lon]; pts.push(ll); all.push(ll);
      const icon = L.divIcon({ className: 'pin', iconSize: [34, 42], iconAnchor: [17, 40], popupAnchor: [0, -36],
        html: `<span style="--c:${esc(t.color)};animation-delay:${(ti * 4 + k) * 80}ms"><em>${esc(t.emoji)}</em></span>` });
      const img = p.img ? `<img src="${esc(p.img)}" alt="" loading="lazy">` : '';
      L.marker(ll, { icon }).addTo(g).bindPopup(
        `<div class="pop">${img}<b>${esc(p.n)}</b><small>${esc(t.name)}${p.d ? ' · ' + esc(p.d) : ''}</small>${p.note ? `<p>${esc(p.note)}</p>` : ''}</div>`,
        { maxWidth: 260 });
    });
    if (t.route && pts.length > 1) L.polyline(pts, { color: t.color, weight: 3, opacity: .75, dashArray: '6 8', className: 'route' }).addTo(g);
    groups.push(g);
  });
  if (all.length) map.fitBounds(L.latLngBounds(all).pad(0.2));
  document.querySelectorAll('.trip').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.trip').forEach(x => x.classList.toggle('on', x === b));
    const i = +b.dataset.i;
    if (i < 0) { if (all.length) map.flyToBounds(L.latLngBounds(all).pad(0.2), { duration: 1.2 }); return; }
    const g = groups[i]; if (g && g.getLayers().length) map.flyToBounds(g.getBounds().pad(0.35), { duration: 1.2, maxZoom: 13 });
  }));
})();
