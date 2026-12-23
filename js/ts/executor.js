// Armadillo.ts: o worker onde roda o código sem tela. O jogo encerra este worker se ele passar do tempo.
importScripts('motor.js');
// o código da pessoa não alcança a rede nem abre outro worker
for (const n of ['fetch', 'XMLHttpRequest', 'WebSocket', 'EventSource', 'WebTransport', 'indexedDB', 'caches', 'BroadcastChannel', 'Worker', 'SharedWorker']) { try { Object.defineProperty(self, n, { value: undefined, writable: true, configurable: true }); } catch { /* alguns navegadores não deixam trocar */ } }
const importa = self.importScripts, envia = self.postMessage.bind(self);
self.importScripts = undefined; self.postMessage = undefined;
// promessa solta que falha é erro da missão (as provas mostram), não do jogo
self.addEventListener('unhandledrejection', e => e.preventDefault());
self.onmessage = async e => {
  self.onmessage = null;
  const r = await OFICINA.rodar(e.data, (nome, js) => (0, eval)(`(function (require, module, exports) {${js}\n})\n//# sourceURL=${nome}`));
  envia(r);
};
void importa;
