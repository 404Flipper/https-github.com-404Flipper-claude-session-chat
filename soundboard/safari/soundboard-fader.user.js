// ==UserScript==
// @name         Soundboard YouTube-Fader
// @description  Experiment: lässt die Soundboard-App YouTube-Pads auf iPhone und iPad faden.
// @version      1.0.0
// @match        https://www.youtube-nocookie.com/embed/*
// @run-at       document-end
// @inject-into  content
// @grant        none
// ==/UserScript==

// iOS ignoriert die Lautstärke von Videos. Dieses Skript leitet den Ton des
// Videos durch einen eigenen Regler (Web Audio), den die Soundboard-App über
// Nachrichten steuert. Es liest oder speichert nichts und sendet nur seinen
// Zustand an die App.
(() => {
  'use strict';
  const APPS = ['https://404flipper.github.io', 'http://localhost:8080'];
  if (window === window.parent) return; // nur im eingebetteten Player

  let ctx, gain, meter, video, app = '', wanted = 1, state = 'waiting', quiet = 0;

  const report = () => { if (app) window.parent.postMessage({ soundboardFader: state }, app); };
  const set = next => { if (next !== state) { state = next; report(); } };

  addEventListener('message', e => {
    if (e.source !== window.parent || !APPS.includes(e.origin)) return;
    const value = e.data?.soundboardGain;
    if (typeof value !== 'number' || !(value >= 0 && value <= 1)) return;
    if (!app) { app = e.origin; report(); }
    wanted = value;
    if (gain) gain.gain.setTargetAtTime(value, ctx.currentTime, 0.02);
  });

  // Erst umleiten, wenn Web Audio wirklich läuft; sonst wäre das Video stumm.
  function connect() {
    const found = document.querySelector('video');
    if (!app || !found || found === video || ctx?.state !== 'running') return;
    try {
      const source = ctx.createMediaElementSource(found);
      gain ??= new GainNode(ctx, { gain: wanted });
      meter ??= new AnalyserNode(ctx, { fftSize: 2048 });
      source.connect(meter).connect(gain).connect(ctx.destination);
      video = found;
      quiet = 0;
      set('active');
    } catch { set('failed'); }
  }

  // iOS gibt Web Audio nur nach einer Berührung in genau diesem Fenster frei.
  function unlock() {
    if (!app) return;
    try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { /* egal */ }
    ctx ??= new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === 'running') connect();
    else ctx.resume().then(connect, () => {});
  }
  for (const type of ['pointerup', 'touchend', 'click']) addEventListener(type, unlock, { capture: true, passive: true });

  setInterval(() => {
    connect();
    if (!video || state === 'failed') return;
    if (ctx.state !== 'running') { ctx.resume().catch(() => {}); return set('waiting'); }
    // Kommt trotz laufendem Video nichts an, gibt iOS den Ton nicht heraus.
    const samples = new Float32Array(meter.fftSize);
    meter.getFloatTimeDomainData(samples);
    const playing = !video.paused && !video.muted && video.readyState > 2;
    if (samples.some(s => s !== 0)) quiet = 0;
    else if (playing) quiet++;
    set(quiet >= 6 ? 'silent' : 'active');
  }, 1000);
})();
