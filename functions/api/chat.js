// Cloudflare Pages adapter: runs the existing Vercel handler in api/chat.js (single source for prompt + prices).
import handler from '../../api/chat.js';

export async function onRequest({ request, env }) {
  globalThis.process ??= { env: {} };
  globalThis.process.env ??= {};
  globalThis.process.env.ANTHROPIC_API_KEY = env.ANTHROPIC_API_KEY || '';

  let body = {};
  if (request.method === 'POST') { try { body = await request.json(); } catch { body = {}; } }
  const req = {
    method: request.method,
    body,
    headers: { 'x-forwarded-for': request.headers.get('cf-connecting-ip') || 'unknown' },
    socket: {},
  };

  return new Promise((resolve) => {
    const res = {
      code: 200,
      status(c) { this.code = c; return this; },
      json(o) { resolve(new Response(JSON.stringify(o), { status: this.code, headers: { 'content-type': 'application/json' } })); },
    };
    Promise.resolve(handler(req, res)).catch(() => res.status(500).json({ error: 'chat error' }));
  });
}
