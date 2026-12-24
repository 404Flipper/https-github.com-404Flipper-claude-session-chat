const ID = /^[\w-]{11}$/;

function seconds(t) {
  if (!t) return 0;
  if (/^\d+s?$/.test(t)) return parseInt(t, 10);
  const m = /^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?$/.exec(t);
  return m ? (+m[1] || 0) * 3600 + (+m[2] || 0) * 60 + (+m[3] || 0) : 0;
}

// Liest Video-ID und Startzeit aus allen üblichen Link-Formen, sonst null.
export function parseYouTubeLink(text) {
  text = text.trim();
  if (ID.test(text)) return { videoId: text, start: 0 };
  let url;
  try { url = new URL(/^https?:\/\//i.test(text) ? text : `https://${text}`); } catch { return null; }
  const host = url.hostname.replace(/^(www|m|music)\./, '');
  const path = url.pathname.split('/').filter(Boolean);
  let id;
  if (host === 'youtu.be') id = path[0];
  else if (host === 'youtube.com' || host === 'youtube-nocookie.com')
    id = ['shorts', 'live', 'embed', 'v'].includes(path[0]) ? path[1] : url.searchParams.get('v');
  if (!ID.test(id ?? '')) return null;
  return { videoId: id, start: seconds(url.searchParams.get('t') ?? url.searchParams.get('start')) };
}
