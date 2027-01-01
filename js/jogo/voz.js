// Armadillo.ts: a voz do bicho, calculada na hora com Web Audio, sem arquivo. Tem controle próprio nos ajustes, separado dos sons
// do jogo. Toca quando a pessoa termina uma lição ou clica no bicho; nunca sozinha.
let ligada = true, a = null, saida = null;
export const vozLigada = () => ligada;
export function ligarVoz(v) { ligada = !!v; }

const vezes = (n, f) => { for (let i = 0; i < n; i++) f(i); };
function falar(t) {
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  [0, .12, .24].forEach(d => sopro(t + d, .08, .6, 1500, { ate: 900, q: 1.5, ataque: .03 })); vezes(7, i => sopro(t + .5 + i * .085, .06, .6, i % 2 ? 2600 : 3400, { ate: 1300, q: 1, ataque: .008 })); return 1.2;
}
let ultima = 0;
export function vozDoBicho() {
  if (!ligada || document.hidden || performance.now() - ultima < 900) return;
  try {
    if (!a) { a = new (window.AudioContext || window.webkitAudioContext)(); saida = a.createGain(); saida.gain.value = 0.62; saida.connect(a.destination); }
    if (a.state === 'suspended') a.resume();
    ultima = performance.now(); falar(a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
