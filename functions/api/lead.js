// Cloudflare Pages Function: POST /api/lead -> message in Telegram.
// Variables and Secrets (Cloudflare -> Pages project -> Settings):
//   TELEGRAM_BOT_TOKEN  token from @BotFather (Secret)
//   TELEGRAM_CHAT_ID    chat id that should receive leads

const FIELDS = [
  ['route', 'Напрямок'],
  ['city', 'Місто'],
  ['from', 'Звідки'],
  ['to', 'Куди'],
  ['date', 'Дата'],
  ['seats', 'Місць'],
  ['name', "Ім'я"],
  ['tel', 'Телефон'],
  ['pick', 'Адреса посадки'],
  ['dir', 'Напрямок трансферу'],
  ['flight', 'Номер рейсу'],
  ['lang', 'Мова сайту'],
  ['msg', 'Коментар'],
  ['page', 'Сторінка'],
  ['utm_source', 'utm_source'],
  ['utm_medium', 'utm_medium'],
  ['utm_campaign', 'utm_campaign'],
  ['utm_term', 'utm_term'],
  ['utm_content', 'utm_content'],
  ['gclid', 'gclid'],
  ['fbclid', 'fbclid'],
];

const esc = (s) => String(s).replace(/[&<>]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]));
const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { 'content-type': 'application/json; charset=utf-8' } });

export async function onRequestPost({ request, env }) {
  let data;
  try {
    data = await request.json();
  } catch {
    return json({ ok: false, error: 'bad_json' }, 400);
  }
  if (data.hp) return json({ ok: true }); // honeypot
  const tel = String(data.tel || '').trim();
  if (tel.length < 5 || tel.length > 120) return json({ ok: false, error: 'tel' }, 400);
  if (!env.TELEGRAM_BOT_TOKEN || !env.TELEGRAM_CHAT_ID) return json({ ok: false, error: 'not_configured' }, 500);

  const lines = ['<b>Нова заявка SBUS</b>'];
  for (const [key, label] of FIELDS) {
    const v = String(data[key] || '').trim().slice(0, 500);
    if (v) lines.push(`${label}: ${esc(v)}`);
  }
  const country = request.cf && request.cf.country;
  if (country) lines.push(`Країна: ${esc(country)}`);

  const r = await fetch(`https://api.telegram.org/bot${env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ chat_id: env.TELEGRAM_CHAT_ID, text: lines.join('\n'), parse_mode: 'HTML', disable_web_page_preview: true }),
  });
  if (!r.ok) return json({ ok: false, error: 'telegram' }, 502);
  return json({ ok: true });
}

export async function onRequest() {
  return json({ ok: false, error: 'method' }, 405);
}
