// Contact form endpoint: validates the submission and emails it through our own
// mailbox over SMTP. No third-party form service and no npm dependencies.
// Settings come from Vercel environment variables (never commit them):
//   SMTP_HOST, SMTP_PORT (465 = TLS, 587 = STARTTLS), SMTP_USER, SMTP_PASS,
//   MAIL_TO (where leads go), MAIL_FROM (optional, defaults to SMTP_USER)
const net = require('net');
const tls = require('tls');
const os = require('os');

const FIELDS = { form: 'Form', name: 'Name', email: 'Email', phone: 'Phone', website: 'Website', market: 'Target market', message: 'Message' };
const EMAIL_RE = /^[^\s@<>()",;:]+@[^\s@<>()",;:]+\.[a-z]{2,}$/i;
const hits = new Map(); // best-effort per-instance rate limit (the Vercel firewall rate-limits this path too)
const MAX_BODY = 20000;
const LINK = /https?:\/\/|www\./i;

function clean(v, max) { return String(v == null ? '' : v).replace(/\r\n?/g, '\n').trim().slice(0, max); }
function oneLine(v) { return v.replace(/[\r\n]+/g, ' '); }
function b64(s) { return Buffer.from(s, 'utf8').toString('base64'); }
function wrap76(s) { return s.replace(/.{1,76}/g, '$&\r\n'); }
function encWord(s) { return /^[\x20-\x7e]*$/.test(s) ? s : '=?UTF-8?B?' + b64(s) + '?='; }

function hostOf(u) { try { return new URL(u).host.toLowerCase(); } catch (e) { return ''; } }
// Browsers always send Origin (or at least Referer) on a form POST; scripts posting from elsewhere don't match.
function sameSite(req) {
  const host = String(req.headers['x-forwarded-host'] || req.headers.host || '').toLowerCase();
  const from = hostOf(req.headers.origin) || hostOf(req.headers.referer);
  return !!host && from === host;
}
// Link spam: real leads give at most a website or two.
function looksSpammy(f) {
  return f.message.split(LINK).length > 4 || LINK.test(f.name) || /<a\s|\[url=/i.test(f.message);
}

function parse(raw, type) {
  return type.includes('json') ? JSON.parse(raw || '{}') : Object.fromEntries(new URLSearchParams(raw));
}
function readBody(req) {
  const type = String(req.headers['content-type'] || '');
  const b = req.body; // Vercel pre-parses JSON and urlencoded bodies
  if (b && typeof b === 'object' && !Buffer.isBuffer(b)) return Promise.resolve(b);
  if (typeof b === 'string' || Buffer.isBuffer(b)) return Promise.resolve(parse(String(b), type));
  return new Promise((resolve, reject) => {
    let raw = '';
    req.on('data', c => { raw += c; if (raw.length > MAX_BODY) { reject(new Error('too large')); req.destroy(); } });
    req.on('end', () => { try { resolve(parse(raw, type)); } catch (e) { reject(e); } });
    req.on('error', reject);
  });
}

// Minimal SMTP client: EHLO, optional STARTTLS, AUTH LOGIN, one message.
function smtpSend({ host, port, user, pass, from, to, data }) {
  return new Promise((resolve, reject) => {
    const secure = port === 465 || process.env.SMTP_SECURE === 'true';
    let sock = secure ? tls.connect({ host, port, servername: host }) : net.connect({ host, port });
    let buf = '', waiter = null;
    const timer = setTimeout(() => fail(new Error('SMTP timeout')), 8000);
    function fail(err) { clearTimeout(timer); try { sock.destroy(); } catch (e) {} reject(err); }
    function attach(s) {
      s.setEncoding('utf8');
      s.on('data', chunk => {
        buf += chunk;
        let m;
        // a complete reply ends with a line "NNN text" (no dash after the code)
        while ((m = buf.match(/^(?:\d{3}-[^\n]*\n)*(\d{3}) [^\n]*\n/))) {
          buf = buf.slice(m[0].length);
          if (waiter) { const w = waiter; waiter = null; w(parseInt(m[1], 10), m[0]); }
        }
      });
      s.on('error', fail);
    }
    attach(sock);
    const reply = () => new Promise(r => { waiter = (code, text) => r({ code, text }); });
    async function cmd(line, ok) {
      if (line != null) sock.write(line + '\r\n');
      const r = await reply();
      if (!ok.includes(r.code)) throw new Error('SMTP ' + r.code + ' after ' + String(line || 'connect').split(' ')[0]);
      return r;
    }
    (async () => {
      const me = os.hostname() || 'localhost';
      await cmd(null, [220]);
      let ehlo = await cmd('EHLO ' + me, [250]);
      if (!secure && /STARTTLS/i.test(ehlo.text)) {
        await cmd('STARTTLS', [220]);
        sock.removeAllListeners('data');
        sock = tls.connect({ socket: sock, servername: host });
        attach(sock);
        await new Promise((r, j) => { sock.once('secureConnect', r); sock.once('error', j); });
        await cmd('EHLO ' + me, [250]);
      } else if (!secure) {
        throw new Error('Server offers no TLS; refusing to send the password in clear text');
      }
      await cmd('AUTH LOGIN', [334]);
      await cmd(b64(user), [334]);
      await cmd(b64(pass), [235]);
      await cmd('MAIL FROM:<' + from + '>', [250]);
      await cmd('RCPT TO:<' + to + '>', [250, 251]);
      await cmd('DATA', [354]);
      await cmd(data.replace(/^\./gm, '..') + '\r\n.', [250]);
      sock.write('QUIT\r\n');
      clearTimeout(timer);
      sock.end();
      resolve();
    })().catch(fail);
  });
}

// Lead source (Mash, 10 Dec 2026): the site stores first and last touch in localStorage
// (ca_first, ca_last) and every form posts them with form_page. Printed as a "Source" block.
const TOUCH = [['landing_page', 'Landing page'], ['referrer', 'Referrer'], ['utm_source', 'utm_source'], ['utm_medium', 'utm_medium'], ['utm_campaign', 'utm_campaign'], ['utm_term', 'utm_term'], ['gclid', 'gclid'], ['time', 'Time']];
function touchObj(v) {
  if (typeof v === 'string') { try { v = JSON.parse(v); } catch (e) { return null; } }
  return v && typeof v === 'object' && !Array.isArray(v) ? v : null;
}
function touchLines(label, v) {
  const t = touchObj(v);
  if (!t) return [label + ': none recorded'];
  const out = [label + ':'];
  for (const [k, name] of TOUCH) {
    let val = oneLine(clean(t[k], 500));
    if (k === 'referrer' && !val) val = '(direct, no referrer)';
    if (val) out.push('  ' + name + ': ' + val);
  }
  return out;
}
function sourceBlock(body) {
  const firstT = touchObj(body.ca_first), lastT = touchObj(body.ca_last);
  return [
    'Source',
    '------',
    'Form sent from: ' + (oneLine(clean(body.form_page, 500)) || 'unknown'),
    ...touchLines('First touch', firstT),
    ...(lastT ? touchLines('Last touch', lastT) : ['Last touch: none (no outside referrer, UTM or gclid since the first visit)']),
  ];
}

module.exports = async (req, res) => {
  const wantsJson = String(req.headers['content-type'] || '').includes('json');
  const done = (status, body) => {
    if (!wantsJson && status === 200) { res.statusCode = 303; res.setHeader('Location', '/contact-success'); return res.end(); }
    res.statusCode = status;
    res.setHeader('Content-Type', 'application/json');
    res.setHeader('Cache-Control', 'no-store');
    res.end(JSON.stringify(body));
  };
  if (req.method !== 'POST') { res.setHeader('Allow', 'POST'); return done(405, { ok: false, error: 'Method not allowed' }); }
  if (!/json|x-www-form-urlencoded/.test(String(req.headers['content-type'] || ''))) return done(415, { ok: false, error: 'Unsupported content type' });
  if (parseInt(req.headers['content-length'] || '0', 10) > MAX_BODY) return done(413, { ok: false, error: 'Too large' });
  if (!sameSite(req)) return done(403, { ok: false, error: 'Forbidden' });

  let body;
  try { body = (await readBody(req)) || {}; } catch (e) { return done(400, { ok: false, error: 'Bad request' }); }

  // honeypot: bots fill every field, people never see this one
  if (clean(body.company_site, 200)) return done(200, { ok: true });

  const f = {};
  for (const k of Object.keys(FIELDS)) f[k] = clean(body[k], k === 'message' ? 5000 : 300);
  if (!EMAIL_RE.test(f.email)) return done(400, { ok: false, error: 'Enter a valid email address.' });
  if (looksSpammy(f)) return done(200, { ok: true }); // pretend success so spammers don't adapt

  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'unknown';
  const now = Date.now(), recent = (hits.get(ip) || []).filter(t => now - t < 10 * 60 * 1000);
  if (recent.length >= 5) return done(429, { ok: false, error: 'Too many requests. Please try again later.' });
  recent.push(now); hits.set(ip, recent);

  const { SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, MAIL_TO, MAIL_FROM } = process.env;
  if (!SMTP_HOST || !SMTP_USER || !SMTP_PASS || !MAIL_TO) {
    console.error('contact: SMTP environment variables are not set');
    return done(500, { ok: false, error: 'Form is not configured yet.' });
  }
  const from = MAIL_FROM || SMTP_USER;
  const subject = (/audit|^auForm$/i.test(f.form) ? 'Free audit request' : 'New inquiry') + ' from ' + oneLine(f.name || f.email);
  const lines = Object.keys(FIELDS).filter(k => f[k]).map(k => FIELDS[k] + ': ' + (k === 'message' ? '\n' + f[k] : oneLine(f[k])));
  lines.push('', 'Page: ' + oneLine(clean(req.headers.referer, 300) || 'unknown'), 'IP: ' + ip);
  lines.push('', ...sourceBlock(body));
  const msg = [
    'From: "CaseAuthority website" <' + from + '>',
    'To: <' + MAIL_TO + '>',
    'Reply-To: <' + f.email + '>',
    'Subject: ' + encWord(oneLine(subject)),
    'Date: ' + new Date().toUTCString().replace('GMT', '+0000'),
    'Message-ID: <' + now + '.' + Math.random().toString(36).slice(2) + '@' + (from.split('@')[1] || 'localhost') + '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: base64',
    '',
    wrap76(b64(lines.join('\r\n'))).trimEnd(),
  ].join('\r\n');

  try {
    await smtpSend({ host: SMTP_HOST, port: parseInt(SMTP_PORT || '465', 10), user: SMTP_USER, pass: SMTP_PASS, from, to: MAIL_TO, data: msg });
    return done(200, { ok: true });
  } catch (e) {
    console.error('contact: send failed:', e.message);
    return done(502, { ok: false, error: 'Could not send right now.' });
  }
};
