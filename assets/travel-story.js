// Trang nhật ký hành trình: lộ trình vẽ tay, bản đồ bật lên khi bấm "Xem vị trí", bản đồ toàn hành trình ở cuối trang
(() => {
  const S = window.STORY;
  if (!S) return;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tiles = () => L.tileLayer('https://{s}.basemaps.cartocdn.com/light_all/{z}/{x}/{y}{r}.png', {
    maxZoom: 19, subdomains: 'abcd',
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> &copy; <a href="https://carto.com/attributions">CARTO</a>'
  });
  const places = {};
  S.days.forEach(d => d.places.forEach(p => { places[p.k] = Object.assign({ color: d.color }, p); }));
  const pin = (p, act) => L.divIcon({ className: 'spin' + (act ? ' act' : ''), iconSize: [26, 26], iconAnchor: [13, 13],
    html: `<span style="--dc:${p.color}">${p.k}</span>` });


  // 0) xem ảnh lớn
  const lb = document.querySelector('.lightbox');
  if (lb) {
    let list = [], idx = 0, title = '';
    const img = lb.querySelector('img'), cap = lb.querySelector('figcaption');
    const show = () => {
      img.src = list[idx]; img.alt = title;
      cap.textContent = list.length > 1 ? `${title} · ${idx + 1}/${list.length}` : title;
      lb.classList.toggle('multi', list.length > 1);
    };
    document.querySelectorAll('.lb-open').forEach(b => b.addEventListener('click', () => {
      try { list = JSON.parse(b.dataset.photos); } catch (e) { list = []; }
      if (!list.length) return;
      idx = 0; title = b.dataset.title || ''; show();
      lb.showModal ? lb.showModal() : lb.setAttribute('open', '');
    }));
    const step = d => { idx = (idx + d + list.length) % list.length; show(); };
    lb.querySelector('.lb-prev').addEventListener('click', () => step(-1));
    lb.querySelector('.lb-next').addEventListener('click', () => step(1));
    lb.querySelector('.lb-x').addEventListener('click', () => lb.close());
    lb.addEventListener('click', ev => { if (ev.target === lb) lb.close(); });
    lb.addEventListener('keydown', ev => { if (ev.key === 'ArrowLeft') step(-1); if (ev.key === 'ArrowRight') step(1); });
  }

  // 1) lộ trình vẽ tay: chạy một lần khi cuộn tới
  const route = document.querySelector('.route');
  if (route) {
    const start = () => {
      route.classList.add('go');
      route.querySelectorAll('animate').forEach(a => { try { reduce ? a.endElement() : a.beginElement(); } catch (e) {} });
    };
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver(es => { if (es.some(x => x.isIntersecting)) { start(); io.disconnect(); } }, { threshold: .35 });
      io.observe(route);
    } else start();
  }

  if (!window.L) return;

  // 2) "Xem vị trí": bản đồ trong hộp thoại
  const dlg = document.querySelector('.mapdlg');
  let dmap = null, dmark = null;
  document.querySelectorAll('.where').forEach(b => b.addEventListener('click', () => {
    const p = places[b.dataset.k]; if (!p || !dlg) return;
    dlg.querySelector('.dlg-t').textContent = p.n;
    if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
    if (!dmap) { dmap = L.map('dmap', { zoomControl: true }); tiles().addTo(dmap); }
    setTimeout(() => {
      dmap.invalidateSize();
      dmap.setView([p.lat, p.lon], 15);
      if (dmark) dmark.remove();
      dmark = L.marker([p.lat, p.lon], { icon: pin(p, true) }).addTo(dmap);
    }, 60);
  }));
  if (dlg) {
    dlg.querySelector('.dlg-x').addEventListener('click', () => dlg.close ? dlg.close() : dlg.removeAttribute('open'));
    dlg.addEventListener('click', ev => { if (ev.target === dlg) dlg.close(); });
  }

  // 3) bản đồ toàn hành trình (đứng yên, không chạy theo khi cuộn)
  const box = document.getElementById('smap');
  if (!box) return;
  const map = L.map(box, { scrollWheelZoom: false });
  tiles().addTo(map);
  box.addEventListener('click', () => map.scrollWheelZoom.enable(), { once: true });
  const arc = (a, b) => {
    const pts = [], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, cx = mx + (b[1] - a[1]) * 0.18, cy = my - (b[0] - a[0]) * 0.18;
    for (let t = 0; t <= 1.0001; t += 0.04) pts.push([(1 - t) * (1 - t) * a[0] + 2 * (1 - t) * t * cx + t * t * b[0], (1 - t) * (1 - t) * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]]);
    return pts;
  };
  (S.flights || []).forEach(f => L.polyline(arc(f.a, f.b), { color: '#B8955A', weight: 1.5, dashArray: '2 6' }).addTo(map));
  const all = [], dayB = [];
  S.days.forEach(d => {
    const pts = d.places.map(p => [p.lat, p.lon]);
    pts.forEach(x => all.push(x));
    if (pts.length > 1) L.polyline(pts, { color: d.color, weight: 2.5, opacity: .9 }).addTo(map);
    d.places.forEach(p => L.marker([p.lat, p.lon], { icon: pin(places[p.k]), title: p.n }).addTo(map).bindTooltip(p.n));
    dayB.push(pts.length ? L.latLngBounds(pts) : null);
  });
  const allB = L.latLngBounds(all);
  map.fitBounds(allB.pad(0.12));
  document.querySelectorAll('.chip-d').forEach(c => c.addEventListener('click', () => {
    document.querySelectorAll('.chip-d').forEach(x => x.classList.toggle('on', x === c));
    const i = +c.dataset.day, b = i < 0 ? allB.pad(0.12) : dayB[i] && dayB[i].pad(0.3);
    if (b) reduce ? map.fitBounds(b, { maxZoom: 14 }) : map.flyToBounds(b, { duration: 1, maxZoom: 14 });
  }));
})();
