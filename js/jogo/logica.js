// Armadillo.ts: regras puras (sem tela), testadas em testes/jogo.mjs. Números digitados, níveis e XP.

// ---------- números digitados ----------
// Arredonda para exibir (vírgula em PT, separador de milhar)
export function fmt(x, casas = 1, lang = 'pt') {
  if (x == null || Number.isNaN(x)) return '—';
  const r = Math.round(x * 10 ** casas) / 10 ** casas;
  return r.toLocaleString(lang === 'en' ? 'en-US' : 'pt-BR', { maximumFractionDigits: casas });
}
// Lê um número digitado em PT ou EN ("12,5", "12.5", " 3 ", "1.000.000" e "1 000 000" valem um milhão)
export function lerNumero(txt) {
  let s = String(txt ?? '').trim().replace(/\s/g, '').replace('−', '-');
  if (/^\d{1,3}([.,]\d{3}){2,}$/.test(s)) s = s.replace(/[.,]/g, '');
  s = s.replace(',', '.');
  if (!/^[-+]?(\d+\.?\d*|\.\d+)$/.test(s)) return null;
  return Number(s);
}
// Confere um número digitado: resp = { valor, tol?, erros?: [{ valor, fb }] }
export function conferirNumero(txt, resp) {
  let x = lerNumero(txt);
  if (x == null) return { ok: false, motivo: 'invalido' };
  const tol = resp.tol ?? 0;
  // "1.250" pode ser mil duzentos e cinquenta ou um vírgula vinte e cinco: vale a leitura que combina com a resposta
  if (/^-?\d{1,3}[.,]\d{3}$/.test(txt.trim()) && Math.abs(resp.valor) >= 100) x = Number(txt.trim().replace(/[.,]/, ''));
  if (Math.abs(x - resp.valor) <= tol + 1e-9) return { ok: true, x, alvo: resp.valor };
  const erro = (resp.erros || []).find(e => Math.abs(x - e.valor) <= (e.tol ?? tol) + 1e-9);
  return { ok: false, motivo: erro ? 'conhecido' : 'longe', erro, x, alvo: resp.valor };
}

// ---------- calibração das previsões ----------
// previsoes: lista de { conf: 1 | 2 | 3, certa: bool }. Devolve, por nível de certeza, quantas e quantas certas.
export function calibracao(previsoes) {
  const niveis = [1, 2, 3].map(conf => {
    const l = previsoes.filter(p => p.conf === conf);
    return { conf, total: l.length, certas: l.filter(p => p.certa).length };
  });
  const surpresas = previsoes.filter(p => p.conf === 3 && !p.certa).length;
  return { niveis, surpresas, total: previsoes.length };
}

// ---------- XP e nível (como no Silk.web: o nível sobe a cada faixa de XP) ----------
export const XP = { licao: 20, desafio: 40, semErro: 10, revisao: 5, diagnostico: 10 };
// Faixas crescentes: 0, 40, 100, 180, 280, 400, 540, 700...
export function limiteNivel(k) { return 20 * k * (k + 1); }
export function nivelPorXP(xp) {
  let k = 0;
  while (xp >= limiteNivel(k + 1)) k++;
  const base = limiteNivel(k), prox = limiteNivel(k + 1);
  return { nivel: k + 1, dentro: xp - base, faixa: prox - base };
}
