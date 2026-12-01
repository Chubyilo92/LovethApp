// Cloudflare Pages advanced mode: saves waitlist emails to the WAITLIST KV namespace, serves everything else as static files.
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/join' && request.method === 'POST') {
      let email = '', ad = 'x', honey = '';
      try {
        const form = await request.formData();
        email = String(form.get('email') || '').trim().toLowerCase().slice(0, 200);
        ad = String(form.get('ad') || 'x').replace(/[^ab]/g, '').slice(0, 1) || 'x';
        honey = String(form.get('_honey') || '');
      } catch (e) {}
      const ok = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
      if (ok && !honey && env.WAITLIST) {
        const at = new Date().toISOString();
        await env.WAITLIST.put(`${at}_${crypto.randomUUID().slice(0, 8)}`, JSON.stringify({ email, ad, at }));
      }
      const dest = ad === 'x' ? '/' : `/${ad}/done`;
      return Response.redirect(new URL(ok ? dest : `/${ad === 'x' ? 'b' : ad}/thanks`, url).toString(), 303);
    }
    return env.ASSETS.fetch(request);
  }
};
