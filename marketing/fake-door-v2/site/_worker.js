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
    const res = await env.ASSETS.fetch(request);
    // Show the price in the visitor's own currency on the price screen.
    if (/(\/pay(\.html)?|^\/[ab]\/(index\.html)?)$/.test(url.pathname) && (res.headers.get('content-type') || '').includes('text/html')) {
      const cc = (request.cf && request.cf.country) || '';
      const p = (cc === '' || cc === 'GB') ? null : (PRICES[cc] || (EURO.has(cc) ? PRICES.EUR : PRICES.US));
      if (p) {
        const html = (await res.text()).split('£0.96').join(p.week).split('96p').join(p.week).split('Less than £1 a week').join('Less than ' + p.under + ' a week').split('£49.99').join(p.year).split('£0').join(p.zero);
        const h = new Headers(res.headers); h.delete('content-length');
        return new Response(html, { status: res.status, headers: h });
      }
    }
    return res;
  }
};
const PRICES = {
  US: { under: '$1', week: '$0.96', year: '$49.99', zero: '$0' },
  CA: { under: 'CA$1.50', week: 'CA$1.34', year: 'CA$69.99', zero: 'CA$0' },
  AU: { under: 'A$1.60', week: 'A$1.53', year: 'A$79.99', zero: 'A$0' },
  NZ: { under: 'NZ$1.70', week: 'NZ$1.63', year: 'NZ$84.99', zero: 'NZ$0' },
  IE: { under: '€1.10', week: '€1.06', year: '€54.99', zero: '€0' },
  EUR: { under: '€1.10', week: '€1.06', year: '€54.99', zero: '€0' },
};
const EURO = new Set(['IE','FR','DE','NL','BE','ES','IT','PT','AT','FI','LU','GR','SK','SI','EE','LV','LT','MT','CY','HR']);
