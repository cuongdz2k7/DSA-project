(function () {
 'use strict';

 const layer = { A: 0, B: 1, C: 1, D: 2, E: 2, F: 2 };
 const svgNS = 'http://www.w3.org/2000/svg';
 const sqlTokens = /--[^\n]*|'(?:''|[^'])*'|\b(?:WITH|RECURSIVE|VALUES|AS|UNION|SELECT|FROM|JOIN|ON|CROSS|WHERE|DISTINCT|CREATE|INDEX)\b|\b(?:person|parent_child|params|reached)\b|\b\d+\b/g;
 const sqlPhases = ['Khởi tạo A', 'Vòng 1 · B và C', 'Vòng 2 · JOIN', 'Vòng 2 · UNION', 'Vòng 3 · Tập rỗng', 'Trả 6 cạnh'];
 const controls = `
  <button data-v2-action="prev">← Bước trước</button>
  <button class="v2-primary" data-v2-action="play">▶ Phát</button>
  <button data-v2-action="next">Bước tiếp →</button>
  <button data-v2-action="reset">↺ Chạy lại</button>
  <label>Tốc độ <select data-v2-speed>
    <option value="1400">Chậm</option><option value="950" selected>Vừa</option>
    <option value="600">Nhanh</option>
  </select></label><output data-v2-counter></output>`;

 function enhanceSql(block, filename) {
  const code = block.querySelector('code');
  const raw = code.textContent;
  const lines = [{text: '', step: null}];
  for (const chunk of code.childNodes) {
   const step = chunk.nodeType === Node.ELEMENT_NODE ? chunk.dataset.dbStep : null;
   chunk.textContent.split('\n').forEach((part, i) => {
    if (i) lines.push({text: '', step: null});
    lines.at(-1).text += part;
    if (step != null && part.trim()) lines.at(-1).step = step;
   });
  }
  const editor = document.createElement('div');
  editor.className = 'fg-sql-editor';
  const bar = document.createElement('div');
  bar.className = 'fg-sql-bar';
  bar.innerHTML = '<span class="fg-sql-lights" aria-hidden="true"></span><span class="fg-sql-file"></span><span class="fg-sql-phase"></span><button type="button">Sao chép</button>';
  bar.querySelector('.fg-sql-file').textContent = filename;
  block.before(editor);
  editor.append(bar, block);
  code.replaceChildren();
  lines.forEach(({text, step}, index) => {
   const line = document.createElement('span');
   line.className = 'fg-sql-line';
   line.dataset.line = index + 1;
   if (step != null) line.dataset.dbStep = step;
   let cursor = 0;
   for (const match of text.matchAll(sqlTokens)) {
    line.append(text.slice(cursor, match.index));
    const token = document.createElement('span');
    const value = match[0];
    token.className = 'fg-sql-' + (value[0] === "'" ? 'literal' : value.startsWith('--') ? 'comment' :
     /^\d/.test(value) ? 'number' : value === value.toUpperCase() ? 'keyword' : 'table');
    token.textContent = value;
    line.append(token);
    cursor = match.index + value.length;
   }
   line.append(text.slice(cursor));
   code.append(line);
   if (index < lines.length - 1) code.append('\n');
  });
  const button = bar.querySelector('button');
  button.addEventListener('click', async () => {
   try {
    await navigator.clipboard.writeText(raw);
    button.textContent = 'Đã sao chép';
   } catch {
    const range = document.createRange();
    range.selectNodeContents(code);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    button.textContent = 'Mã đã được chọn';
   }
  });
  return bar.querySelector('.fg-sql-phase');
 }

 function drawArrow(lesson, edge, reverse, delay = 0) {
  lesson.draw(edge, delay, reverse);
  const arrow = edge.nextElementSibling;
  lesson.fx(arrow, [{opacity: 0}, {opacity: 1}], {delay:(delay + 660)*lesson.speed,duration:150*lesson.speed});
  if (FGMotion.reduced) return;
  const dot = document.createElementNS(svgNS, 'circle');
  dot.setAttribute('r', '4');
  dot.setAttribute('class', 'kx-dot fg-db-dot');
  edge.ownerSVGElement.append(dot);
  const length = edge.getTotalLength();
  lesson.tween((delay + 660) * lesson.speed, progress => {
   const fraction = (progress * (delay + 660) - delay) / 660;
   dot.style.visibility = fraction < 0 ? 'hidden' : 'visible';
   const point = edge.getPointAtLength(Math.max(0, Math.min(length, length * (reverse ? 1-fraction : fraction))));
   dot.setAttribute('cx', point.x);
   dot.setAttribute('cy', point.y);
  }, () => dot.remove());
 }

 function initAll(controllers, register) {
  const schema = document.querySelector('#query-database-schema');
  const sourceGraph = schema.querySelector('svg');
  document.querySelectorAll('[data-db-graph-copy]').forEach(host =>
   host.append(sourceGraph.cloneNode(true)));

  for (const slide of document.querySelectorAll('[data-db-lesson]')) {
   slide.classList.add('v2-slide');
   slide.dataset.kahn = 'true';
   const dock = document.createElement('div');
   dock.className = 'v2-controls kx-controls';
   dock.setAttribute('role', 'group');
   dock.setAttribute('aria-label', 'Điều khiển minh họa truy xuất');
   dock.innerHTML = controls;
   slide.querySelector('.fg-content').append(dock);
   const phase = [...slide.querySelectorAll('.fg-db-sql')].map(block =>
    enhanceSql(block, slide.id === 'query-recursive-sql' ? 'ancestors.sql' : 'indexes.sql'))[0];
   const status = slide.querySelector('[data-db-status]');
   const stages = [...slide.querySelectorAll('[data-db-step]')];
   const graph = slide.querySelector('svg');
   const nodes = graph ? [...graph.querySelectorAll('.fg-db-nodes > g')] : [];
   const edges = graph ? [...graph.querySelectorAll('[data-db-edge]')] : [];
   edges.forEach(edge => {
    const length = edge.getTotalLength();
    const tip = edge.getPointAtLength(length);
    const back = edge.getPointAtLength(length - 6);
    const angle = Math.atan2(tip.y - back.y, tip.x - back.x) * 180 / Math.PI;
    const arrow = document.createElementNS(svgNS, 'path');
    arrow.setAttribute('class', 'fg-db-arrow');
    arrow.setAttribute('d', 'M0 0 L-10 -4 L-10 4 Z');
    arrow.setAttribute('transform', 'translate('+tip.x+' '+tip.y+') rotate('+angle+')');
    edge.after(arrow);
   });
   const rows = [...slide.querySelectorAll('.fg-db-table tbody tr')];
   const messages = {
    'query-database-schema': [
     'Hai cột ID trong bảng cạnh cùng tham chiếu đến PERSON.ID.',
     'Hồ sơ E tạo một đỉnh duy nhất. Dòng E, B trong bảng quan hệ tạo cạnh E → B.',
     'Dòng E, C tạo thêm cạnh E → C. Hai cạnh cùng xuất phát từ đỉnh E.'
    ],
    'query-bfs-sql': [
     'Bắt đầu tại A, độ sâu 0.',
     'Tra ChildID = A. Thu được B và C cùng hai cạnh vào A.',
     'Tra ChildID theo cả B và C. Thu được D, E, F và bốn cạnh. Dừng ở lớp 2.'
    ]
   }[slide.id];
   const stepsFor = el => el.dataset.dbStep.split(/\s+/).map(Number);
   const eventCount = messages?.length || Math.max(...stages.flatMap(stepsFor)) + 1;
   const isLayerSlide = slide.id === 'query-bfs-sql';
   const mergeResult = slide.querySelector('[data-db-merge-result]');
   const queryRows = slide.querySelector('[data-db-query-rows]');

   const hold = slide.id === 'query-round-trips' ? 3200 : 2500;
   const controller = register(slide, Array.from({length: eventCount}, (_, step) => ({step, hold})), ({step}) => {
    if (status) status.textContent = messages[step];
    if (phase) phase.textContent = slide.id === 'query-recursive-sql' ? sqlPhases[step] : 'PostgreSQL';
    for (const el of stages) el.classList.toggle('is-db-active', stepsFor(el).includes(step));
    const reachedDepth = Math.min(step, 2);
    if (mergeResult) mergeResult.style.visibility = step === 3 ? 'visible' : 'hidden';
    if (queryRows) {
     queryRows.hidden = step !== 5;
     slide.querySelector('[data-db-result-wait]').hidden = step === 5;
    }
    const selectedEdge = ['', 'EB', 'EC'][step];
    nodes.forEach(node => {
     const id = node.dataset.dbPerson;
     node.classList.toggle('is-db-future', (isLayerSlide && layer[id] > step) || (queryRows && layer[id] > reachedDepth));
     node.classList.toggle('is-db-active', isLayerSlide ? layer[id] === step :
      queryRows ? step === 3 ? id === 'E' : step < 3 && layer[id] === reachedDepth : Boolean(selectedEdge?.includes(id)));
    });
    edges.forEach(edge => {
     const depth = layer[edge.dataset.dbEdge[0]];
     edge.classList.toggle('is-db-future', (isLayerSlide && depth > step) || (queryRows && depth > reachedDepth));
     edge.classList.toggle('is-db-active', isLayerSlide ? depth === step :
      queryRows ? step === 5 || (step === 3 ? edge.dataset.dbEdge[0] === 'E' : step < 3 && depth === step) : edge.dataset.dbEdge === selectedEdge);
    });
    if (rows.length) {
     rows.forEach(row => row.classList.toggle('is-db-active', Boolean(selectedEdge) &&
      row.cells[0].textContent === 'E' && (row.cells.length === 3 || row.cells[1].textContent === selectedEdge[1])));
    }
   }, ({step}, lesson) => {
    if (isLayerSlide) {
     nodes.filter(node => layer[node.dataset.dbPerson] === step).forEach((node, i) =>
      lesson.fx(node.firstElementChild, FGMotion.popFrames(.84), {delay:(500+i*80)*lesson.speed,duration:330*lesson.speed}));
     edges.filter(edge => layer[edge.dataset.dbEdge[0]] === step).forEach((edge,i) => drawArrow(lesson,edge,true,i*75));
    } else if (slide === schema) {
     const row = rows.find(row => row.classList.contains('is-db-active') && row.cells.length === 2);
     const edge = edges.find(edge => edge.classList.contains('is-db-active'));
     const from = nodes.find(node => node.dataset.dbPerson === edge.dataset.dbEdge[0]);
     lesson.fly(row.getBoundingClientRect(), from, edge.dataset.dbEdge.split('').join(' → '));
     drawArrow(lesson, edge, false, 610);
     lesson.fx(from.firstElementChild, [{transform:'scale(.88)'},{transform:'scale(1)'}], {delay:440*lesson.speed});
    }
    if (step === 3 && mergeResult) {
     lesson.fx(mergeResult, FGMotion.popFrames(), {delay: 240 * lesson.speed});
    }
    if (queryRows && (step === 1 || step === 2)) {
     nodes.filter(node => layer[node.dataset.dbPerson] === step).forEach((node, i) =>
      lesson.fx(node.firstElementChild, FGMotion.popFrames(.84), {delay:(470+i*75)*lesson.speed,duration:350*lesson.speed}));
     edges.filter(edge => layer[edge.dataset.dbEdge[0]] === step).forEach((edge,i) => drawArrow(lesson,edge,true,i*70));
    }
    if (queryRows && step === 5) {
     queryRows.querySelectorAll('tbody tr').forEach((row, i) =>
      lesson.fx(row, [{opacity:0,transform:'translateX(-8px)'},{opacity:1,transform:'translateX(0)'}],
       {delay:(100+i*100)*lesson.speed,duration:300*lesson.speed}));
    }
    if (slide.id === 'query-round-trips') {
     const lane = slide.querySelector('.is-db-active');
     const app = lane.querySelector('[data-db-app]');
     const server = lane.querySelector('[data-db-server]');
     // A new packet starts only after the previous leg arrives.
     const legs = step === 1 ? ['A', 'B, C', 'B, C', 'D, E, F'] : ['A, k = 2', '6 cạnh'];
     const segment = 650 * lesson.speed;
     if (!FGMotion.reduced) {
      let launched = -1;
      lesson.tween(segment * legs.length, progress => {
       const leg = Math.min(legs.length - 1, Math.floor(progress * legs.length));
       if (leg === launched) return;
       launched = leg;
       const [from, to] = leg % 2 ? [server, app] : [app, server];
       lesson.fly(from.getBoundingClientRect(), to, legs[leg]);
      });
     }
    }
    if (slide.id === 'query-subgraph') {
     const active = slide.querySelector('.is-db-active');
     const subgraph = slide.querySelector('.fg-db-pipeline b:nth-of-type(2)');
     if (step === 1) lesson.fly(subgraph.getBoundingClientRect(), active, 'Đồ thị con');
     if (step === 2) lesson.fly(active.getBoundingClientRect(), subgraph, 'Cache hit');
     lesson.pop(active);
    }
   }, controllers);
   if (slide === schema) {
    const intro = controller.intro.bind(controller);
    controller.intro = () => {
     intro();
     if (controller.cursor !== 0) return;
     rows.forEach((row, i) => controller.fx(row, [{opacity:.35},{opacity:1}],
      {delay:(90+(i%6)*62)*controller.speed,duration:280*controller.speed}));
     edges.forEach((edge, i) => {
      controller.draw(edge, 420+i*70);
      controller.fx(edge.nextElementSibling, [{opacity:0},{opacity:1}],
       {delay:(1080+i*70)*controller.speed,duration:140*controller.speed});
     });
    };
   }
  }
 }

 window.OUTLOOK_SECTION = {initAll};
})();
