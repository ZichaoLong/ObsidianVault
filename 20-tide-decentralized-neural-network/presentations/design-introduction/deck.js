(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const data = JSON.parse(byId('frame-data').textContent);
  const trials = JSON.parse(byId('trial-data').textContent);
  const frames = [...document.querySelectorAll('.frame')];
  const viewport = byId('viewport');
  const stage = byId('stage');
  const prev = byId('prev'), next = byId('next');
  const notesDialog = byId('notes-dialog'), tocDialog = byId('toc-dialog'), lab = byId('lab-dialog');
  let index = 0;
  function resize() {
    stage.style.transform = 'scale(' + Math.max(.1, Math.min(viewport.clientWidth / 1600, viewport.clientHeight / 900)) + ')';
  }
  function show(value, hash = true) {
    index = Math.max(0, Math.min(frames.length - 1, value));
    frames.forEach((frame, n) => {
      frame.classList.toggle('active', n === index);
      frame.setAttribute('aria-hidden', String(n !== index));
    });
    const d = data[index];
    prev.disabled = index === 0;
    next.disabled = index === frames.length - 1;
    viewport.scrollTop = 0;
    byId('position').textContent = (d.slide+1)+'.'+(d.step+1)+' · '+(index+1)+'/'+frames.length;
    byId('live').textContent = d.title;
    if (hash) history.replaceState(null, '', '#'+(d.slide+1)+'.'+(d.step+1));
  }
  function fromHash() {
    const match = location.hash.match(/^#(\d+)\.(\d+)$/);
    if (!match) return show(0, false);
    const target = data.findIndex(d => d.slide === Number(match[1])-1 && d.step === Number(match[2])-1);
    show(target < 0 ? 0 : target, false);
  }
  function notes() {
    const d = data[index];
    byId('notes-title').textContent = (d.slide+1)+'.'+(d.step+1)+' · '+d.title;
    byId('notes-body').textContent = d.notes;
    const list = byId('notes-sources');
    list.replaceChildren();
    for (const ref of d.refs) {
      const li = document.createElement('li'), a = document.createElement('a');
      a.textContent = ref.label; a.href = ref.href; a.target = '_blank'; a.rel = 'noopener';
      li.append(a); list.append(li);
    }
    notesDialog.showModal();
  }
  data.forEach((d, n) => {
    if (d.step !== 0) return;
    const button = document.createElement('button'), number = document.createElement('span');
    button.dataset.stopId = d.id;
    number.textContent = String(d.slide+1).padStart(2,'0');
    button.append(number, d.topic);
    button.addEventListener('click', () => { show(n); tocDialog.close(); });
    byId('toc-list').append(button);
  });

  // All numerical results are precomputed from the reference graph at build time.
  const choices = byId('choices');
  let item = 0;
  function updateTrial() {
    const options = Object.fromEntries(new FormData(choices));
    const key = Object.values(options).join(',');
    const record = trials[key][item];
    const svg = byId('lab-graph');
    svg.querySelector('[data-live="x"] text').textContent = 'x = '+record.x;
    svg.querySelector('[data-live="p"]').style.display = options.private === 'none' ? 'none' : '';
    svg.querySelector('[data-live="q"]').style.display = options.remember === 'off' ? 'none' : '';
    svg.querySelector('[data-delay] text').textContent = options.delay+' 拍';
    svg.querySelectorAll('[data-node]').forEach(node => {
      node.classList.toggle('winner', record.active.includes(node.dataset.node));
    });
    svg.querySelectorAll('[data-edge]').forEach(path => {
      const edge = path.dataset.edge;
      const silent = edge !== 'sm' && (edge[0] === 's' ?
        !Object.hasOwn(record.reports, edge[1]) : !Object.hasOwn(record.packets, edge[0]));
      path.classList.toggle('silent', silent);
      path.classList.toggle('sent', !silent);
    });
    byId('item-time').textContent = '时间 '+(1+4*item)+' 输入 '+record.x;
    for (const n of [0,1]) byId('item-'+n).setAttribute('aria-pressed', String(n === item));
    const out = byId('trial-output'), info = byId('summary');
    const candidates = Object.keys(record.reports);
    const group = candidates.length ? record.active.join('、') || '都放弃' : '无候选';
    const branch = (node, i) => {
      if (!candidates.includes(node)) return '<div class="trace-cell">'+node+' 未收到输入</div>';
      const packet = record.packets[node];
      return '<div class="trace-cell"><strong>'+node+' · '+(packet ? '入选' : '落选')+'</strong>'+
        '<div class="score">报告　'+record.reports[node]+'</div>'+
        '<div class="score">评分　ℓ = '+record.scores[node]+'</div>'+
        '<div class="control">控制　c = '+record.controls[i]+'</div>'+
        (packet ? '<div class="payload">发往 m　强度 w = '+packet[0]+'　内容 z = '+packet[1]+'</div>' :
                  '<div class="payload">没有发往 m 的消息</div>')+'</div>';
    };
    info.innerHTML = ['u','v'].map(branch).join('')+
      (options.private === 'none' ? '' : '<div class="state">v 留下的记忆 p = '+record.p+'</div>');
    info.setAttribute('aria-label','圈内选择 '+group);
    const times = trials[key].flatMap(row => row.arrivals.map(cols => cols[0]+' 拍得 '+cols[4]));
    const header = ['时刻','合计 a','强度 r','旧 q','输出 o','留下 q'];
    const cell = (tag, x) => '<'+tag+'>'+x+'</'+tag+'>';
    const rows = record.arrivals.map(cols => '<tr>'+cols.map((v,k)=>
      cell('td', options.remember === 'off' && (k === 3 || k === 5) ? '—' : v)).join('')+'</tr>');
    out.innerHTML = '<p class="report">两项的全部输出　'+times.join('，')+'</p>'+
      '<table><caption>第'+(item+1)+'项在 m 的每次接收</caption><thead><tr>'+
      header.map(h => cell('th',h)).join('')+'</tr></thead><tbody>'+rows.join('')+'</tbody></table>';
  }
  // Enter at the relevant binding when there is an exact counterpart.
  const presets = {
    fields: {}, packing: {payload:'packed',item:1}, subset: {rule:'upper'}, write: {}, remember: {item:1}, private: {xs:'negative',private:'all'},
    adopt: {xs:'negative',private:'all',item:1}, joint: {rule:'joint'},
    allocation: {rule:'quad'}, address: {rule:'skip'}, solution: {delay:'1'},
    later: {delay:'1',item:1},
  };
  let lastOrigin = null;
  function openTrial() {
    if (lastOrigin !== index) {
      const preset = presets[data[index].id] || {};
      for (const select of choices.querySelectorAll('select')) {
        select.value = preset[select.name] || select.options[0].value;
      }
      item = preset.item || 0;
      lastOrigin = index;
    }
    updateTrial();
    lab.showModal();
    lab.scrollTop = 0;
  }
  choices.addEventListener('change', updateTrial);
  choices.addEventListener('reset', () => {
    item = 0;
    setTimeout(updateTrial, 0);
  });
  for (const n of [0,1]) byId('item-'+n).onclick = () => { item = n; updateTrial(); };

  prev.onclick = () => show(index-1);
  next.onclick = () => show(index+1);
  byId('replay').onclick = () => show(data.findIndex(d => d.slide === data[index].slide));
  byId('notes').onclick = notes;
  function openCode() {
    const code = byId('code-dialog');
    code.showModal();
    code.scrollTop = 0;
  }
  byId('code').onclick = openCode;
  byId('lab').onclick = openTrial;
  byId('toc').onclick = () => tocDialog.showModal();
  byId('fullscreen').onclick = async () => {
    try { if (document.fullscreenElement) await document.exitFullscreen(); else await document.documentElement.requestFullscreen(); }
    catch (_) { byId('live').textContent = '当前浏览器未进入全屏，可用浏览器全屏功能。'; }
  };
  document.querySelectorAll('[data-close]').forEach(b => b.onclick = () => b.closest('dialog').close());
  document.addEventListener('keydown', e => {
    if (document.querySelector('dialog[open]') || e.ctrlKey || e.metaKey || e.altKey) return;
    if (e.target.matches('button, a, input, textarea, select') && [' ','Enter'].includes(e.key)) return;
    if (['ArrowRight','ArrowDown','PageDown',' '].includes(e.key)) { e.preventDefault(); show(index+1); }
    else if (['ArrowLeft','ArrowUp','PageUp'].includes(e.key)) { e.preventDefault(); show(index-1); }
    else if (e.key === 'Home') { e.preventDefault(); show(0); }
    else if (e.key === 'End') { e.preventDefault(); show(frames.length-1); }
    else if (e.key.toLowerCase() === 'n') notes();
    else if (e.key.toLowerCase() === 'g') tocDialog.showModal();
    else if (e.key.toLowerCase() === 'l') openTrial();
    else if (e.key.toLowerCase() === 'c') openCode();
  });
  let touchX = null;
  stage.addEventListener('touchstart', e => { touchX = e.touches.length===1 ? e.touches[0].clientX : null; }, {passive:true});
  stage.addEventListener('touchend', e => {
    if (touchX !== null) {
      const dx = e.changedTouches[0].clientX-touchX;
      if (Math.abs(dx)>60) show(index+(dx<0?1:-1));
    }
    touchX = null;
  }, {passive:true});
  addEventListener('resize',resize);
  addEventListener('hashchange',fromHash);
  window.tideDeck = { data, show, get index(){return index;}, get total(){return frames.length;} };
  resize();
  fromHash();
})();
