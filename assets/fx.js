(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // hiện dần khi cuộn tới
  const els = document.querySelectorAll('.reveal, .mod, .st, article h2, article img, .admonition, .tbx, .bh, .lf, .mline');
  if (!reduce && 'IntersectionObserver' in window) {
    els.forEach(el => el.classList.add('rv'));
    const io = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      const el = en.target, sib = el.parentElement ? [...el.parentElement.children].filter(x => x.classList.contains('rv')) : [];
      el.style.transitionDelay = Math.min(sib.indexOf(el), 8) * 55 + 'ms';
      el.classList.add('in'); io.unobserve(el);
    }), { rootMargin: '0px 0px -8% 0px' });
    els.forEach(el => io.observe(el));
  }
  // bảng rộng: bóng mờ mép khi còn cột bị khuất, gợi ý vuốt ngang
  document.querySelectorAll('.tbx').forEach(w => {
    const t = w.querySelector('.tbl'); if (!t) return;
    const h = document.createElement('div'); h.className = 'tbx-h'; h.textContent = 'Vuốt ngang để xem thêm cột →'; w.appendChild(h);
    const upd = () => {
      const m = t.scrollWidth - t.clientWidth;
      w.classList.toggle('scr', m > 2); w.classList.toggle('sl', t.scrollLeft > 2); w.classList.toggle('sr', t.scrollLeft < m - 2);
    };
    t.addEventListener('scroll', upd, { passive: true }); addEventListener('resize', upd); upd();
  });
  // chữ chạy ở trang chủ
  const r = document.getElementById('role');
  if (r) {
    let roles = []; try { roles = JSON.parse(r.dataset.roles || '[]'); } catch (e) {}
    if (reduce || roles.length < 2) { r.textContent = roles[0] || ''; }
    else {
      let i = 0, j = 0, del = false;
      const tick = () => {
        const w = roles[i];
        r.textContent = w.slice(0, j);
        if (!del && j === w.length) { del = true; return setTimeout(tick, 1600); }
        if (del && j === 0) { del = false; i = (i + 1) % roles.length; }
        j += del ? -1 : 1; setTimeout(tick, del ? 35 : 70);
      };
      tick();
    }
  }
  // đếm số
  document.querySelectorAll('.count').forEach(c => {
    const n = +c.dataset.n || 0; if (reduce || !n) { c.textContent = n; return; }
    let k = 0; const step = () => { k += Math.max(1, Math.ceil(n / 30)); c.textContent = Math.min(k, n); if (k < n) requestAnimationFrame(step); };
    setTimeout(step, 300);
  });
  // chế độ cập nhật: mở web với ?sua một lần (thoát bằng ?thoat)
  try {
    if (/[?&]sua\b/.test(location.search)) localStorage.setItem('chris-edit', '1');
    if (/[?&]thoat\b/.test(location.search)) localStorage.removeItem('chris-edit');
    if (localStorage.getItem('chris-edit') === '1') document.documentElement.classList.add('edit-on');
  } catch (e) {}
  // nút đổi nền sáng / tối (nhớ lựa chọn của người xem; không có localStorage thì chỉ đổi trong trang)
  const thm = document.querySelector('.thm');
  if (thm) {
    const root = document.documentElement, os = matchMedia('(prefers-color-scheme: dark)');
    const cur = () => root.getAttribute('data-theme') || (os.matches ? 'dark' : 'light');
    const lbl = () => { const d = cur() === 'dark'; thm.setAttribute('aria-label', d ? 'Chuyển sang nền sáng' : 'Chuyển sang nền tối'); thm.title = thm.getAttribute('aria-label'); };
    thm.addEventListener('click', () => {
      const next = cur() === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('chris-theme', next); } catch (e) {}
      lbl();
    });
    if (os.addEventListener) os.addEventListener('change', lbl);
    lbl();
  }
  // chọn luồng ở trang chủ
  document.querySelectorAll('.sopt').forEach(btn => btn.addEventListener('click', () => {
    document.querySelectorAll('.sopt').forEach(x => { x.classList.toggle('on', x === btn); x.setAttribute('aria-selected', x === btn); });
    document.querySelectorAll('.spane').forEach(p => p.classList.toggle('on', p.id === btn.dataset.sp));
  }));
  // mở bản đồ chi tiết khi vào bằng #ban-do
  const det = document.getElementById('ban-do');
  const openMap = () => {
    if (!det || det.tagName !== 'DETAILS' || !location.hash) return;
    let t = null; try { t = document.querySelector(decodeURIComponent(location.hash)); } catch (e) {}
    if (location.hash === '#ban-do' || (t && det.contains(t))) { det.open = true; if (t && t !== det) setTimeout(() => t.scrollIntoView({block: 'start'}), 60); }
  };
  openMap(); window.addEventListener('hashchange', openMap);
  // mục lục: tô mục đang đọc
  const tl = [...document.querySelectorAll('.toc a[href^="#"]')];
  if (tl.length && 'IntersectionObserver' in window) {
    const map = new Map(tl.map(a => [decodeURIComponent(a.getAttribute('href').slice(1)), a]));
    const io2 = new IntersectionObserver(es => es.forEach(en => {
      if (!en.isIntersecting) return;
      tl.forEach(a => a.classList.remove('act')); const a = map.get(en.target.id); if (a) a.classList.add('act');
    }), { rootMargin: '-110px 0px -70% 0px' });
    document.querySelectorAll('article h2[id], article h3[id]').forEach(h => io2.observe(h));
  }
  // mục lục thu gọn đầu bài: chọn một mục thì đóng lại
  document.querySelectorAll('.mtoc a').forEach(a => a.addEventListener('click', () => { const d = a.closest('details'); if (d) d.open = false; }));
  // menu một hàng: mép mờ khi còn mục bị khuất, đưa mục đang mở vào tầm nhìn
  const nv = document.querySelector('header nav');
  if (nv) {
    const edge = () => {
      const max = nv.scrollWidth - nv.clientWidth;
      nv.classList.toggle('nv-l', max > 2 && nv.scrollLeft > 2);
      nv.classList.toggle('nv-r', max > 2 && nv.scrollLeft < max - 2);
    };
    const on = nv.querySelector('a.on');
    if (on && nv.scrollWidth > nv.clientWidth) nv.scrollLeft += on.getBoundingClientRect().left - nv.getBoundingClientRect().left - (nv.clientWidth - on.offsetWidth) / 2;
    edge();
    nv.addEventListener('scroll', edge, { passive: true });
    addEventListener('resize', edge, { passive: true });
  }
  // trang bài viết: thanh tiến độ đọc (theo phần thân bài) + nút về đầu trang
  const art = document.querySelector('.post article');
  if (art) {
    const bar = document.createElement('div'); bar.className = 'rdp'; bar.setAttribute('aria-hidden', 'true');
    bar.innerHTML = '<i></i>'; document.body.appendChild(bar);
    const up = document.createElement('button'); up.type = 'button'; up.className = 'utop';
    up.setAttribute('aria-label', 'Về đầu trang'); up.title = 'Về đầu trang';
    up.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5.5 11.5 12 5l6.5 6.5"/></svg>';
    document.body.appendChild(up);
    const fill = bar.firstChild;
    const rm = matchMedia('(prefers-reduced-motion: reduce)');
    up.addEventListener('click', () => {
      scrollTo({ top: 0, behavior: rm.matches ? 'auto' : 'smooth' });
      const t = document.querySelector('main h1, article h1'); if (t) { t.setAttribute('tabindex', '-1'); t.focus({ preventScroll: true }); }
    });
    let tk = false;
    const prog = () => {
      tk = false;
      const r = art.getBoundingClientRect(), span = r.height - innerHeight * 0.6;
      const f = span > 0 ? Math.min(1, Math.max(0, (innerHeight * 0.25 - r.top) / span)) : 1;
      fill.style.transform = 'scaleX(' + f.toFixed(4) + ')';
      bar.classList.toggle('on', r.top < innerHeight * 0.25);
      up.classList.toggle('on', scrollY > innerHeight * 1.2);
    };
    const req = () => { if (!tk) { tk = true; requestAnimationFrame(prog); } };
    addEventListener('scroll', req, { passive: true }); addEventListener('resize', req, { passive: true });
    addEventListener('load', req); prog();
  }
  // trang bài viết: nút chép link tới từng mục (h2, h3 có id)
  if (art) {
    const base = location.href.split('#')[0];
    art.querySelectorAll('h2[id], h3[id]').forEach(hd => {
      const name = hd.textContent.trim();
      const b = document.createElement('button'); b.type = 'button'; b.className = 'hcopy';
      b.title = 'Chép link tới mục này'; b.setAttribute('aria-label', 'Chép link tới mục: ' + name);
      b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 13.5a4 4 0 0 0 5.66 0l3.17-3.17a4 4 0 0 0-5.66-5.66l-1.2 1.2"/><path d="M14 10.5a4 4 0 0 0-5.66 0l-3.17 3.17a4 4 0 0 0 5.66 5.66l1.2-1.2"/></svg>';
      const show = msg => {
        b.dataset.m = msg; b.classList.add('ok'); b.setAttribute('aria-label', msg);
        clearTimeout(b._t);
        b._t = setTimeout(() => { b.classList.remove('ok'); b.setAttribute('aria-label', 'Chép link tới mục: ' + name); }, 1800);
      };
      b.addEventListener('click', () => {
        try { history.replaceState(null, '', '#' + hd.id); } catch (e) {}
        const url = base + '#' + hd.id, fail = () => show('Link đã ở thanh địa chỉ');
        try { navigator.clipboard.writeText(url).then(() => show('Đã chép link'), fail); } catch (e) { fail(); }
      });
      hd.appendChild(b);
    });
  }
  // trang bài viết: bấm vào hình để phóng to (dialog .imz), bấm hình trong khung để xem cỡ gốc
  if (art && typeof HTMLDialogElement === 'function') {
    const imgs = [...art.querySelectorAll('img')].filter(im => !im.closest('a, button'));
    if (imgs.length) {
      const dl = document.createElement('dialog'); dl.className = 'imz'; dl.setAttribute('aria-label', 'Hình phóng to');
      dl.innerHTML = '<div class="imz-bar"><span class="imz-cap"></span><button type="button" class="imz-tg" aria-pressed="false">Phóng lớn</button>' +
        '<button type="button" class="imz-x" aria-label="Đóng">✕</button></div><div class="imz-box"><img alt=""></div>';
      document.body.appendChild(dl);
      const big = dl.querySelector('img'), cap = dl.querySelector('.imz-cap'), tg = dl.querySelector('.imz-tg'), box = dl.querySelector('.imz-box');
      let from = null;
      const fit = () => {
        const nw = big.naturalWidth || 760, nh = big.naturalHeight || 500, cs = getComputedStyle(box);
        const bw = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
        const bh = box.clientHeight - parseFloat(cs.paddingBottom);
        // SVG: kích thước tự nhiên không có nghĩa, chỉ lấy tỷ lệ; ảnh raster không phóng quá 2 lần
        const fw = nw * Math.min(bw / nw, bh / nh, /\.svg($|\?)/i.test(big.src) ? Infinity : 2);
        big.style.width = Math.round(dl.classList.contains('full') ? Math.max(1100, fw * 1.5) : fw) + 'px';
      };
      const setFull = on => { dl.classList.toggle('full', on); tg.setAttribute('aria-pressed', on ? 'true' : 'false'); tg.textContent = on ? 'Vừa màn hình' : 'Phóng lớn'; if (dl.open) fit(); };
      big.addEventListener('load', () => { if (dl.open) fit(); });
      addEventListener('resize', () => { if (dl.open) fit(); }, { passive: true });
      const open = im => {
        from = im; big.src = im.currentSrc || im.src; big.alt = im.alt || ''; cap.textContent = im.alt || '';
        setFull(false);
        try { dl.showModal(); } catch (e) { return; }
        // màn hình hẹp: hình vừa màn hình không lớn hơn trong bài, nên mở thẳng chế độ phóng lớn (vuốt ngang để xem)
        if (box.clientWidth < 600) setFull(true);
        document.documentElement.classList.add('imz-on'); fit(); box.scrollTo(0, 0); tg.focus();
      };
      const shut = () => { if (dl.open) dl.close(); };
      dl.addEventListener('close', () => { document.documentElement.classList.remove('imz-on'); if (from) from.focus({ preventScroll: true }); });
      dl.querySelector('.imz-x').addEventListener('click', shut);
      tg.addEventListener('click', () => setFull(!dl.classList.contains('full')));
      big.addEventListener('click', () => setFull(!dl.classList.contains('full')));
      dl.addEventListener('click', e => { if (e.target === dl || e.target === box) shut(); });
      imgs.forEach(im => {
        im.classList.add('imz-in'); im.tabIndex = 0; im.setAttribute('role', 'button');
        im.setAttribute('aria-label', 'Phóng to hình' + (im.alt ? ': ' + im.alt : ''));
        im.addEventListener('click', () => open(im));
        im.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(im); } });
      });
    }
  }
  // header co lại khi cuộn
  const h = document.querySelector('header');
  addEventListener('scroll', () => h && h.classList.toggle('small', scrollY > 30), { passive: true });
})();
