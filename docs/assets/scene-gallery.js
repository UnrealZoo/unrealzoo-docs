/* Scene Gallery — 关键词搜索 + 标签筛选 + 详情弹层 */
(function () {
  var root = document.getElementById('scene-gallery-app');
  if (!root) return;

  var dataUrl = root.getAttribute('data-data');
  var assetBase = root.getAttribute('data-assets') || '../assets/';
  var L = {};

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = text;
    return e;
  }

  function uniq(arr) {
    var out = [];
    (arr || []).forEach(function (x) { if (x && out.indexOf(x) < 0) out.push(x); });
    return out.sort();
  }

  function labelValue(value) {
    return (L.valueLabels || {})[value] || value;
  }

  function populate(select, values, label) {
    select.textContent = '';
    var placeholder = document.createElement('option');
    placeholder.value = '';
    placeholder.textContent = label;
    select.appendChild(placeholder);
    values.forEach(function (v) {
      var option = document.createElement('option');
      option.value = v;
      option.textContent = labelValue(v);
      select.appendChild(option);
    });
  }

  // A shared table anchor remains reachable even after its details are closed.
  function revealAnchor() {
    var id;
    try { id = decodeURIComponent(window.location.hash.slice(1)); } catch (e) { return; }
    var target = document.getElementById(id);
    if (!target) return;
    var parent = target.parentElement;
    while (parent) {
      if (parent.tagName === 'DETAILS') parent.open = true;
      parent = parent.parentElement;
    }
    target.scrollIntoView();
  }
  window.addEventListener('hashchange', revealAnchor);
  if (window.location.hash) revealAnchor();

  fetch(dataUrl).then(function (r) {
    if (!r.ok) throw new Error('Gallery data: ' + r.status);
    return r.json();
  }).then(function (data) {
    L = data.labels || data;
    var scenes = data.scenes || [];
    // Native details start open for no-JS readers; the grid is the compact view.
    if (!window.location.hash) {
      var tableAnchor = document.getElementById('scene-abandoned-district');
      var tableParent = tableAnchor;
      while (tableParent) {
        if (tableParent.tagName === 'DETAILS') tableParent.open = false;
        tableParent = tableParent.parentElement;
      }
    }

    /* ---- 工具栏 ---- */
    var bar = el('div', 'sg-toolbar');
    var row = el('div', 'sg-search-row');
    var search = el('input', 'sg-search');
    search.type = 'search';
    search.placeholder = L.search || 'Search scenes...';
    search.setAttribute('aria-label', search.placeholder);
    row.appendChild(search);
    var clear = el('button', 'sg-btn', L.clear || 'Clear');
    row.appendChild(clear);
    var count = el('span', 'sg-count', '');
    count.setAttribute('aria-live', 'polite');
    row.appendChild(count);
    bar.appendChild(row);

    var frow = el('div', 'sg-filters');
    var selC = el('select'), selS = el('select'), selSt = el('select'),
        selT = el('select'), selU = el('select');
    populate(selC, uniq(scenes.map(function (s) { return s.cats; }).reduce(function (a, b) { return a.concat(b); }, [])), L.category || 'Category');
    populate(selS, uniq(scenes.map(function (s) { return s.scale; }).reduce(function (a, b) { return a.concat(b); }, [])), L.scale || 'Scale');
    populate(selSt, uniq(scenes.map(function (s) { return s.style; }).reduce(function (a, b) { return a.concat(b); }, [])), L.style || 'Style');
    populate(selT, uniq(scenes.map(function (s) { return s.tasks; }).reduce(function (a, b) { return a.concat(b); }, [])), L.task || 'Task');
    populate(selU, uniq(scenes.map(function (s) { return s.ue; })), L.ue || 'UE');
    [selC, selS, selSt, selT, selU].forEach(function (s, i) {
      s.setAttribute('aria-label', [L.category || 'Category', L.scale || 'Scale', L.style || 'Style', L.task || 'Task', L.ue || 'UE'][i]);
      frow.appendChild(s);
    });
    bar.appendChild(frow);
    root.appendChild(bar);

    /* ---- 网格 ---- */
    var grid = el('div', 'sg-grid');
    root.appendChild(grid);
    var pageSize = 24;
    var limit = pageSize;
    var more = el('button', 'sg-more', data.lang === 'zh' ? '显示更多场景' : 'Show more scenes');
    more.type = 'button';
    more.addEventListener('click', function () {
      var previousCount = grid.querySelectorAll('.sg-card').length;
      limit += pageSize;
      render();
      var titles = grid.querySelectorAll('.sg-name');
      if (titles[previousCount]) titles[previousCount].focus();
    });
    root.appendChild(more);

    /* ---- 弹层 ---- */
    var modal = el('div', 'sg-modal');
    modal.setAttribute('role', 'dialog');
    modal.setAttribute('aria-modal', 'true');
    modal.setAttribute('aria-labelledby', 'sg-detail-title');
    var previousFocus = null;
    var previousOverflow = '';
    var box = el('div', 'sg-modal-box');
    modal.appendChild(box);
    document.body.appendChild(modal);
    modal.addEventListener('click', function (e) { if (e.target === modal) closeModal(); });
    document.addEventListener('keydown', function (e) {
      if (!modal.classList.contains('open')) return;
      if (e.key === 'Escape') { e.preventDefault(); closeModal(); return; }
      if (e.key === 'Tab') {
        var focusable = Array.prototype.filter.call(box.querySelectorAll('button, a[href], summary, video[controls], iframe'), function (node) { return node.getClientRects().length > 0; });
        if (!focusable.length) return;
        var first = focusable[0], last = focusable[focusable.length - 1];
        if (e.shiftKey && (document.activeElement === first || !modal.contains(document.activeElement))) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && (document.activeElement === last || !modal.contains(document.activeElement))) { e.preventDefault(); first.focus(); }
      }
    });

    function closeModal() {
      if (!modal.classList.contains('open')) return;
      modal.classList.remove('open');
      box.innerHTML = '';
      document.body.style.overflow = previousOverflow;
      if (previousFocus && previousFocus.isConnected) previousFocus.focus();
    }

    function openDetail(s) {
      previousFocus = document.activeElement;
      previousOverflow = document.body.style.overflow;
      box.innerHTML = '';
      var head = el('div', 'sg-modal-head');
      var h3 = el('h3', null, s.name);
      h3.id = 'sg-detail-title';
      head.appendChild(h3);
      var x = el('button', 'sg-modal-close', '×');
      x.type = 'button';
      x.setAttribute('aria-label', data.lang === 'zh' ? '关闭详情' : 'Close details');
      x.onclick = closeModal;
      head.appendChild(x);
      box.appendChild(head);

      if (s.img) {
        var im = el('img', 'sg-modal-img');
        im.src = assetBase + 'scenes/' + s.img;
        im.alt = s.name;
        box.appendChild(im);
      }
      if (s.videoEmbed) {
        var demo = document.createElement('details');
        var summary = el('summary', null, L.video || 'Demo video');
        demo.appendChild(summary);
        var fr = document.createElement('iframe');
        fr.loading = 'lazy';
        fr.allowFullscreen = true;
        fr.title = s.name;
        demo.appendChild(fr);
        demo.addEventListener('toggle', function () {
          if (demo.open && !fr.getAttribute('src')) fr.src = s.videoEmbed;
        });
        box.appendChild(demo);
      } else if (s.videoLocal) {
        var vd = document.createElement('video');
        // Local demo clips live beside the scenes directory, not inside it.
        vd.src = assetBase + s.videoLocal.replace(/^scenes\//, '');
        vd.preload = 'none';
        vd.controls = true;
        vd.loop = true;
        vd.muted = true;
        vd.playsInline = true;
        vd.style.width = '100%';
        vd.style.borderRadius = '8px';
        vd.style.aspectRatio = '16 / 9';
        box.appendChild(vd);
      } else if (s.videoUrl) {
        var a = el('a', null, L.video || 'Demo video');
        a.href = s.videoUrl;
        a.target = '_blank';
        a.rel = 'noopener';
        box.appendChild(a);
      }
      var rows = [
        [L.category || 'Category', (s.cats || []).map(labelValue).join(', ')],
        [L.scale || 'Scale', (s.scale || []).map(labelValue).join(', ')],
        [L.style || 'Style', (s.style || []).map(labelValue).join(', ')],
        [L.dynamics || 'Dynamics', (s.dyn || []).map(labelValue).join(', ')],
        [L.agents || 'Agents', (s.agents || []).map(labelValue).join(', ')],
        [L.task || 'Tasks', (s.tasks || []).map(labelValue).join(', ')],
        [L.ue || 'UE', s.ue]
      ];
      rows.forEach(function (r) {
        if (!r[1]) return;
        var p = el('div', 'sg-modal-kv');
        p.appendChild(el('b', null, r[0] + ':'));
        p.appendChild(document.createTextNode(r[1]));
        box.appendChild(p);
      });
      if (s.cost) {
        var pc = el('div', 'sg-modal-kv');
        pc.appendChild(el('b', null, (L.cost || 'Cost') + ':'));
        pc.appendChild(document.createTextNode(labelValue(s.cost)));
        box.appendChild(pc);
      }
      if (s.note) {
        var pn = el('div', 'sg-modal-kv', s.note);
        box.appendChild(pn);
      }
      var links = el('div', 'sg-modal-kv');
      if (s.source) {
        var l1 = el('a', null, L.marketplace || 'Marketplace');
        l1.href = s.source;
        l1.target = '_blank';
        l1.rel = 'noopener';
        links.appendChild(l1);
        links.appendChild(document.createTextNode(' · '));
      }
      (s.extra || []).forEach(function (u) {
        var l2 = el('a', null, L.link || 'Link');
        l2.href = u;
        l2.target = '_blank';
        l2.rel = 'noopener';
        links.appendChild(l2);
        links.appendChild(document.createTextNode(' · '));
      });
      var l3 = el('a', null, L.table || 'Full attribute table');
      l3.href = s.anchor || '#scene-list';
      l3.onclick = function () {
        closeModal();
        // Also reveal a closed table when the current hash is unchanged.
        var target = s.anchor && document.getElementById(s.anchor.slice(1));
        var parent = target;
        while (parent) {
          if (parent.tagName === 'DETAILS') parent.open = true;
          parent = parent.parentElement;
        }
      };
      links.appendChild(l3);
      box.appendChild(links);
      modal.classList.add('open');
      document.body.style.overflow = 'hidden';
      box.scrollTop = 0;
      x.focus();
    }

    /* ---- 渲染 ---- */
    function matches(s, q) {
      if (q) {
        var terms = [s.name].concat(s.cats, s.scale, s.style, s.dyn, s.agents, s.tasks, [s.ue], [s.cost]);
        var hay = terms.concat(terms.map(labelValue)).join(' ').toLowerCase();
        if (hay.indexOf(q) < 0) return false;
      }
      if (selC.value && (s.cats || []).indexOf(selC.value) < 0) return false;
      if (selS.value && (s.scale || []).indexOf(selS.value) < 0) return false;
      if (selSt.value && (s.style || []).indexOf(selSt.value) < 0) return false;
      if (selT.value && (s.tasks || []).indexOf(selT.value) < 0) return false;
      if (selU.value && s.ue !== selU.value) return false;
      return true;
    }

    function render() {
      grid.innerHTML = '';
      var q = search.value.trim().toLowerCase();
      var shown = 0;
      scenes.forEach(function (s) {
        if (!matches(s, q)) return;
        shown++;
        if (shown > limit) return;
        var card = el('div', 'sg-card');
        if (s.img) {
          var im = el('img', 'sg-thumb');
          im.src = assetBase + 'scenes/' + s.img;
          im.loading = 'lazy';
          im.alt = s.name;
          im.onclick = function () { openDetail(s); };
          card.appendChild(im);
        } else {
          var ph = el('button', 'sg-noimg', L.noImage || 'No screenshot');
          ph.onclick = function () { openDetail(s); };
          card.appendChild(ph);
        }
        var meta = el('div', 'sg-meta');
        var nm = el('a', 'sg-name', s.name);
        nm.href = '#';
        nm.onclick = function (ev) { ev.preventDefault(); openDetail(s); };
        meta.appendChild(nm);
        var tags = el('div', 'sg-tags');
        (s.cats || []).slice(0, 3).forEach(function (t) { tags.appendChild(el('span', 'sg-tag', labelValue(t))); });
        if (s.ue && s.ue !== '—') tags.appendChild(el('span', 'sg-tag', s.ue));
        meta.appendChild(tags);
        if (s.source) {
          var lk = el('a', 'sg-link', (L.asset || 'Asset link') + ' ↗');
          lk.href = s.source;
          lk.target = '_blank';
          lk.rel = 'noopener';
          lk.onclick = function (ev) { ev.stopPropagation(); };
          meta.appendChild(lk);
        }
        card.appendChild(meta);
        grid.appendChild(card);
      });
      if (!shown) {
        grid.appendChild(el('div', 'sg-empty', L.noResult || 'No scene matches your filters.'));
      }
      count.textContent = data.lang === 'zh'
        ? '显示 ' + Math.min(shown, limit) + ' / ' + shown + ' 个结果 · 共 ' + scenes.length + ' 个场景'
        : 'Showing ' + Math.min(shown, limit) + ' of ' + shown + ' results · ' + scenes.length + ' scenes total';
      more.hidden = shown <= limit;
    }

    function resetPage() { limit = pageSize; render(); }
    search.addEventListener('input', resetPage);
    [selC, selS, selSt, selT, selU].forEach(function (s) { s.addEventListener('change', resetPage); });
    clear.addEventListener('click', function () {
      search.value = '';
      [selC, selS, selSt, selT, selU].forEach(function (s) { s.value = ''; });
      resetPage();
    });
    render();
  }).catch(function (e) {
    root.appendChild(el('div', 'sg-empty', (L.loadError || 'Failed to load gallery data.')));
  });
})();
