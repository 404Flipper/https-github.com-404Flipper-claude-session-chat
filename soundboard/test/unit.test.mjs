import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync } from 'node:fs';
import { Fade } from '../js/audio/fade.js';
import { parseYouTubeLink as parse } from '../js/youtube-link.js';

test('Fade kehrt ohne Sprung um und dauert anteilig', () => {
  const f = new Fade();
  f.set(1, 0);
  f.rampTo(0, 2, 0);
  assert.equal(f.at(0.5), 0.75);
  f.rampTo(1, 0.4, 0.5);
  assert.equal(f.at(0.5), 0.75);
  assert.ok(Math.abs(f.remaining(0.5) - 0.1) < 1e-9);
  assert.equal(f.at(9), 1);
});

test('YouTube-Links', () => {
  const id = 'dQw4w9WgXcQ';
  for (const l of [id, `https://www.youtube.com/watch?v=${id}&list=x`, `youtu.be/${id}?si=abc`, `https://m.youtube.com/shorts/${id}`,
    `https://music.youtube.com/watch?v=${id}`, `https://youtube.com/live/${id}`, `https://www.youtube.com/embed/${id}`])
    assert.equal(parse(l)?.videoId, id, l);
  assert.equal(parse(`https://youtu.be/${id}?t=1m5s`).start, 65);
  assert.equal(parse(`https://youtu.be/${id}?t=42`).start, 42);
  for (const l of ['', 'hallo', 'https://vimeo.com/123', `https://evil.com/watch?v=${id}`, 'https://youtube.com/@kanal']) assert.equal(parse(l), null, l);
});

test('Soundliste ist vollständig', () => {
  const list = JSON.parse(readFileSync(new URL('../sounds/sounds.json', import.meta.url)));
  assert.equal(new Set(list.map(s => s.id)).size, list.length);
  for (const s of list) {
    assert.ok(s.name && s.category && Number.isFinite(s.hue), s.id);
    assert.ok(existsSync(new URL(`../sounds/${s.file}`, import.meta.url)), s.file);
  }
});
