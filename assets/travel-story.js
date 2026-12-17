// Trang nhật ký hành trình: bản đồ dính bên cạnh, cuộn tới điểm nào thì bản đồ bay tới điểm đó
(() => {
  const S = window.STORY, box = document.getElementById('smap');
  if (!S || !box || !window.L) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const map = L.map(box, { scrollWheelZoom: false, zoomControl: true, attributionControl: true });
  L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
    maxZoom: 19, subdomains: 'abcd',
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>'
  }).addTo(map);
  box.addEventListener('click', () => map.scrollWheelZoom.enable(), { once: true });

  // đường bay: cung cong giữa hai sân bay
  const arc = (a, b) => {
    const pts = [], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
    const dx = b[1] - a[1], dy = b[0] - a[0], cx = mx + dx * 0.18, cy = my - dy * 0.18;
    for (let t = 0; t <= 1.0001; t += 0.04) {
      pts.push([(1 - t) * (1 - t) * a[0] + 2 * (1 - t) * t * cx + t * t * b[0], (1 - t) * (1 - t) * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]]);
    }
    return pts;
  };
  const flyB = (S.flights || []).map(f => {
    const line = L.polyline(arc(f.a, f.b), { color: '#66727f', weight: 2, dashArray: '4 8', opacity: .8 }).addTo(map);
    [f.a, f.b].forEach(p => L.circleMarker(p, { radius: 5, color: '#fff', weight: 2, fillColor: '#66727f', fillOpacity: 1 }).addTo(map));
    return line.getBounds();
  });

  const markers = {}, all = [], dayB = [];
  S.days.forEach((d, di) => {
    const pts = d.places.map(p => [p.lat, p.lon]);
    pts.forEach(x => all.push(x));
    if (pts.length > 1) L.polyline(pts, { color: d.color, weight: 4, opacity: .85, className: 'sroute' }).addTo(map);
    d.places.forEach(p => {
      const icon = L.divIcon({ className: 'spin', iconSize: [30, 30], iconAnchor: [15, 15],
        html: `<span style="--dc:${d.color}">${p.k}</span>` });
      markers[p.k] = L.marker([p.lat, p.lon], { icon, title: p.n }).addTo(map)
        .on('click', () => { const el = document.querySelector(`.stop[data-k="${p.k}"]`); if (el) el.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'center' }); });
    });
    dayB.push(pts.length ? L.latLngBounds(pts) : null);
  });
  const allB = L.latLngBounds(all);
  map.fitBounds(allB.pad(0.15));

  const go = (b, z) => {
    if (!b) return;
    const opt = { duration: reduce ? 0 : 1.1, maxZoom: z || 14, padding: [30, 30] };
    if (b.lat !== undefined) { reduce ? map.setView(b, z || 14) : map.flyTo(b, z || 14, { duration: 1.1 }); }
    else reduce ? map.fitBounds(b, opt) : map.flyToBounds(b, opt);
  };
  let cur = null;
  const act = el => {
    if (el === cur) return; cur = el;
    document.querySelectorAll('.stop.on, .dh.on, .fly.on').forEach(x => x.classList.remove('on'));
    Object.values(markers).forEach(m => m.getElement() && m.getElement().classList.remove('act'));
    el.classList.add('on');
    if (el.dataset.k) {
      const m = markers[el.dataset.k];
      if (m) { go(m.getLatLng(), 14); m.getElement() && m.getElement().classList.add('act'); }
    } else if (el.dataset.dayhead !== undefined) {
      const b = dayB[+el.dataset.dayhead]; go(b ? b.pad(0.25) : allB.pad(0.15), 12);
    } else if (el.dataset.fly !== undefined) {
      go(flyB[+el.dataset.fly].pad(0.1), 6);
    } else if (el.dataset.all) {
      go(allB.pad(0.15), 9);
    }
  };
  const io = new IntersectionObserver(es => {
    es.filter(x => x.isIntersecting).forEach(x => act(x.target));
  }, { rootMargin: '-45% 0px -50% 0px' });
  document.querySelectorAll('.stop, .dh, .fly, .food').forEach(el => io.observe(el));
  setTimeout(() => map.invalidateSize(), 300);
})();
