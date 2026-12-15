(() => {
  const q = document.getElementById('q'), box = document.getElementById('results');
  if (!q) return;
  let idx = null, sel = -1;
  const fold = s => s.replace(/đ/g, 'd').replace(/Đ/g, 'D').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
  const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  async function load() { if (!idx) idx = await fetch('/search-index.json').then(r => r.json()).catch(() => []); return idx; }
  async function run() {
    const terms = fold(q.value.trim()).split(/\s+/).filter(Boolean);
    if (!terms.length) { box.style.display = 'none'; return; }
    const data = await load();
    const hits = data.map(p => {
      const t = fold(p.t); let score = 0;
      for (const w of terms) { if (!p.x.includes(w)) return null; score += t.includes(w) ? 10 : 1; }
      return [score, p];
    }).filter(Boolean).sort((a, b) => b[0] - a[0]).slice(0, 10);
    sel = -1;
    box.innerHTML = hits.length ? hits.map(([, p]) => `<a href="${p.u}">${esc(p.t)}<small>${esc(p.s)}${p.g.length ? ' · #' + p.g.map(esc).join(' #') : ''}</small></a>`).join('')
                                : '<div class="none">Không tìm thấy bài nào.</div>';
    box.style.display = 'block';
  }
  q.addEventListener('input', run);
  q.addEventListener('focus', () => { load(); if (q.value) run(); });
  q.addEventListener('keydown', ev => {
    const links = [...box.querySelectorAll('a')];
    if (ev.key === 'ArrowDown' || ev.key === 'ArrowUp') {
      ev.preventDefault(); if (!links.length) return;
      sel = (sel + (ev.key === 'ArrowDown' ? 1 : -1) + links.length) % links.length;
      links.forEach((a, i) => a.classList.toggle('sel', i === sel));
    } else if (ev.key === 'Enter') { const a = links[sel] || links[0]; if (a) location.href = a.href; }
    else if (ev.key === 'Escape') { box.style.display = 'none'; q.blur(); }
  });
  document.addEventListener('click', ev => { if (!ev.target.closest('.search')) box.style.display = 'none'; });
})();
