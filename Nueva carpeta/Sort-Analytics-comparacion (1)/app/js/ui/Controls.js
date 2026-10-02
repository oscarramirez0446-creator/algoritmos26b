/**
 * Controls
 * Construye y gestiona los controles del sidebar.
 * Se alimenta del registro de algoritmos: agregar uno nuevo
 * lo hace aparecer automáticamente en el <select>.
 */
export const SPEEDS = [
  { label: '0.5×', sps: 4 },
  { label: '1×',   sps: 12 },
  { label: '2×',   sps: 35 },
  { label: '4×',   sps: 90 },
  { label: '8×',   sps: 250 },
  { label: '16×',  sps: 800 },
];

export class Controls {
  constructor(opts) {
    const {
      algorithms,
      onAlgorithmChange, onAlgorithmBChange, onModeChange,
      onSizeChange, onCaseChange, onSpeedChange,
      onPlayToggle, onStep, onReset, onNewData, onSoundToggle,
    } = opts;

    this.algorithms = algorithms;

    this.app        = document.querySelector('.app');
    this.modeGroup  = document.getElementById('mode-group');
    this.algoLabel  = document.getElementById('algo-label');
    this.select     = document.getElementById('algo-select');
    this.selectB    = document.getElementById('algo-b-select');
    this.mode       = 'single';
    this.desc       = document.getElementById('algo-desc');
    this.complexity = document.getElementById('algo-complexity');
    this.sizeRange  = document.getElementById('size-range');
    this.sizeVal    = document.getElementById('size-val');
    this.caseGroup  = document.getElementById('case-group');
    this.speedGroup = document.getElementById('speed-group');
    this.btnPlay    = document.getElementById('btn-play');
    this.btnStep    = document.getElementById('btn-step');
    this.btnReset   = document.getElementById('btn-reset');
    this.btnNew     = document.getElementById('btn-new');
    this.btnSound   = document.getElementById('btn-sound');

    this.btnInfo    = document.getElementById('btn-info');
    this.dialog     = document.getElementById('ficha-dialog');
    this.currentAlgorithm = algorithms[0];

    this.statIterations  = document.getElementById('stat-iterations');
    this.statComparisons = document.getElementById('stat-comparisons');
    this.statSwaps       = document.getElementById('stat-swaps');
    this.statSorted      = document.getElementById('stat-sorted');

    this._buildAlgorithmSelect();
    this._buildSpeeds();
    this._bindEvents({
      onAlgorithmChange, onAlgorithmBChange, onModeChange,
      onSizeChange, onCaseChange, onSpeedChange,
      onPlayToggle, onStep, onReset, onNewData, onSoundToggle,
    });

    this.setSpeed(SPEEDS[1]);
    this.updateAlgorithmMeta(algorithms[0]);
    this.setSoundEnabled(true);
  }

  _buildAlgorithmSelect() {
    [this.select, this.selectB].forEach((sel) => {
      this.algorithms.forEach((algo) => {
        const opt = document.createElement('option');
        opt.value = algo.id;
        opt.textContent = algo.name;
        sel.appendChild(opt);
      });
    });
    // B arranca con un algoritmo distinto de A
    if (this.algorithms[1]) this.selectB.value = this.algorithms[1].id;
  }

  _buildSpeeds() {
    SPEEDS.forEach((s, i) => {
      const btn = document.createElement('button');
      btn.textContent = s.label;
      btn.dataset.speed = String(i);
      if (i === 1) btn.classList.add('active');
      this.speedGroup.appendChild(btn);
    });
  }

  _bindEvents(cb) {
    this.select.addEventListener('change', (e) => {
      const algo = this.algorithms.find((a) => a.id === e.target.value);
      this.updateAlgorithmMeta(algo);
      this._syncDistinct();
      cb.onAlgorithmChange?.(algo);
    });

    this.selectB.addEventListener('change', (e) => {
      const algo = this.algorithms.find((a) => a.id === e.target.value);
      this._syncDistinct();
      cb.onAlgorithmBChange?.(algo);
    });

    this.modeGroup.addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-mode]');
      if (!btn || btn.dataset.mode === this.mode) return;
      this.setMode(btn.dataset.mode);
      cb.onModeChange?.(btn.dataset.mode);
    });

    this.sizeRange.addEventListener('input', (e) => {
      const v = Number(e.target.value);
      this.sizeVal.textContent = v;
      cb.onSizeChange?.(v);
    });

    this.caseGroup.addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-case]');
      if (!btn) return;
      this._activate(this.caseGroup, btn);
      cb.onCaseChange?.(btn.dataset.case);
    });

    this.speedGroup.addEventListener('click', (e) => {
      const btn = e.target.closest('button[data-speed]');
      if (!btn) return;
      this._activate(this.speedGroup, btn);
      cb.onSpeedChange?.(SPEEDS[Number(btn.dataset.speed)]);
    });

    this.btnPlay.addEventListener('click', () => cb.onPlayToggle?.());
    this.btnStep.addEventListener('click', () => cb.onStep?.());
    this.btnReset.addEventListener('click', () => cb.onReset?.());
    this.btnNew.addEventListener('click', () => cb.onNewData?.());
    this.btnSound.addEventListener('click', () => cb.onSoundToggle?.());

    /* ── Ficha técnica (modal) ── */
    this.btnInfo.addEventListener('click', () => this.openFicha());
    this.dialog.querySelector('#ficha-close')
      .addEventListener('click', () => this.dialog.close());
    this.dialog.addEventListener('click', (e) => {
      if (e.target === this.dialog) this.dialog.close();
    });
  }

  /** Cambia entre 'single' y 'compare' (sólo UI; la lógica vive en main.js). */
  setMode(mode) {
    this.mode = mode;
    this.app.classList.toggle('is-compare', mode === 'compare');
    this.algoLabel.textContent = mode === 'compare' ? 'Algoritmo A' : 'Algoritmo';
    this._activate(this.modeGroup, this.modeGroup.querySelector(`[data-mode="${mode}"]`));
    this._syncDistinct();
  }

  /** En modo comparación no se puede elegir el mismo algoritmo en A y B. */
  _syncDistinct() {
    const compare = this.mode === 'compare';
    for (const opt of this.select.options)  opt.disabled = compare && opt.value === this.selectB.value;
    for (const opt of this.selectB.options) opt.disabled = compare && opt.value === this.select.value;
  }

  _activate(group, btn) {
    group.querySelectorAll('button').forEach((b) => b.classList.remove('active'));
    btn.classList.add('active');
  }

  updateAlgorithmMeta(algo) {
    this.currentAlgorithm = algo;
    this.desc.textContent = algo.description ?? '';
    this.complexity.innerHTML = '';
    const c = algo.complexity ?? {};
    const labels = { best: 'Mejor', average: 'Promedio', worst: 'Peor', space: 'Espacio' };
    Object.entries(labels).forEach(([key, label]) => {
      if (!c[key]) return;
      const span = document.createElement('span');
      span.textContent = `${label}: ${c[key]}`;
      this.complexity.appendChild(span);
    });
  }

  /** Abre el modal con la ficha técnica del algoritmo actual. */
  openFicha(algo = this.currentAlgorithm) {
    if (!algo) return;
    const f = algo.ficha || {};
    const c = algo.complexity || {};

    this.dialog.querySelector('#ficha-name').textContent    = algo.name;
    this.dialog.querySelector('#ficha-tagline').textContent = algo.description ?? '';
    this.dialog.querySelector('#ficha-idea').textContent    = f.idea ?? '—';

    /* Pasos */
    const pasosEl = this.dialog.querySelector('#ficha-pasos');
    pasosEl.innerHTML = '';
    (f.pasos ?? []).forEach((txt) => {
      const li = document.createElement('li');
      li.textContent = txt;
      pasosEl.appendChild(li);
    });

    /* Chips de complejidad (toma valores de algo.complexity) */
    const chipsEl = this.dialog.querySelector('#ficha-complejidad');
    chipsEl.innerHTML = '';
    [['best', 'Mejor', c.best],
     ['average', 'Promedio', c.average],
     ['worst', 'Peor', c.worst],
     ['space', 'Espacio', c.space]].forEach(([cls, label, value]) => {
      if (!value) return;
      const chip = document.createElement('div');
      chip.className = `ficha-chip ${cls}`;
      chip.innerHTML = `<span class="label">${label}</span><span class="value"></span>`;
      chip.querySelector('.value').textContent = value;
      chipsEl.appendChild(chip);
    });

    /* Justificaciones por caso */
    const j = f.justificacion || {};
    const justEl = this.dialog.querySelector('#ficha-justificacion');
    justEl.innerHTML = '';
    [['best', 'Mejor caso', j.mejor],
     ['average', 'Caso promedio', j.promedio],
     ['worst', 'Peor caso', j.peor]].forEach(([cls, label, txt]) => {
      if (!txt) return;
      const div = document.createElement('div');
      div.className = `ficha-justif ${cls}`;
      const strong = document.createElement('strong');
      strong.textContent = label;
      const span = document.createElement('span');
      span.textContent = txt;
      div.append(strong, span);
      justEl.appendChild(div);
    });

    /* Notas (opcional) */
    const wrap = this.dialog.querySelector('#ficha-notas-wrap');
    if (f.notas) {
      wrap.style.display = '';
      this.dialog.querySelector('#ficha-notas').textContent = f.notas;
    } else {
      wrap.style.display = 'none';
    }

    this.dialog.showModal();
  }

  /** Recibe { iterations, comparisons, swaps, sorted, total }. */
  updateStats({ iterations, comparisons, swaps, sorted, total }) {
    this._setVal(this.statIterations,  iterations);
    this._setVal(this.statComparisons, comparisons);
    this._setVal(this.statSwaps,       swaps);
    this.statSorted.textContent = `${sorted} / ${total}`;
  }

  _setVal(el, val) {
    const s = String(val);
    if (el.textContent === s) return;
    el.textContent = s;
    el.classList.remove('flash');
    void el.offsetWidth; // reinicia la animación
    el.classList.add('flash');
  }

  setSpeed(speed) {
    document.querySelectorAll('#speed-group button').forEach((b) => b.classList.remove('active'));
    const idx = SPEEDS.indexOf(speed);
    this.speedGroup.children[idx]?.classList.add('active');
  }

  setPlaying(playing) {
    this.btnPlay.textContent = playing ? '⏸ Pausar' : '▶ Iniciar';
  }

  setStepEnabled(enabled) {
    this.btnStep.disabled = !enabled;
  }

  setSoundEnabled(enabled) {
    this.btnSound.textContent = enabled ? '🔊 Sonido' : '🔇 Silencio';
    this.btnSound.classList.toggle('sound-off', !enabled);
  }

  getSize() { return Number(this.sizeRange.value); }
  getAlgorithmBId() { return this.selectB.value; }
}