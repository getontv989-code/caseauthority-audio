# Lead source tracking (Mash, 10 Dec 2026). Usage: python3 leadsrc_patch.py public <main|blog>
# 1) Every page: first/last touch capture in localStorage (ca_first, ca_last), a fetch wrapper
#    that adds ca_first, ca_last and form_page to every JSON post to /api/contact and fires
#    gtag generate_lead {form_name} to G-VZP336C3LB after a 2xx, plus Vercel Web Analytics.
# 2) Blog: the in-article form already fires its own generate_lead, so it is tagged to skip the
#    wrapper's event (one event per lead) and its own event gets form_name too.
# Changes nothing visible. Fails the build on any miss.
import sys, os, glob
root = sys.argv[1] if len(sys.argv) > 1 else "public"
mode = sys.argv[2] if len(sys.argv) > 2 else "main"

JS = r"""(function(w,d){var K1='ca_first',K2='ca_last';
function get(k){try{return JSON.parse(w.localStorage.getItem(k)||'null')}catch(e){return null}}
function put(k,v){try{w.localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
try{var q=new URLSearchParams(w.location.search),p=function(n){return(q.get(n)||'').slice(0,300)},ref=d.referrer||'',ext=false;
try{ext=!!ref&&new URL(ref).hostname.replace(/^www\./,'')!==w.location.hostname.replace(/^www\./,'')}catch(e){}
var t={landing_page:w.location.href.slice(0,500),referrer:ref.slice(0,500),utm_source:p('utm_source'),utm_medium:p('utm_medium'),utm_campaign:p('utm_campaign'),utm_term:p('utm_term'),gclid:p('gclid'),time:new Date().toISOString()};
if(!get(K1))put(K1,t);
if(ext||t.utm_source||t.utm_medium||t.utm_campaign||t.utm_term||t.gclid)put(K2,t)}catch(e){}
d.addEventListener('submit',function(e){try{var f=e.target,a=f&&f.getAttribute&&f.getAttribute('action')||'';if(!/\/api\/contact$/.test(a))return;
[['ca_first',JSON.stringify(get(K1))],['ca_last',JSON.stringify(get(K2))],['form_page',w.location.href]].forEach(function(x){var i=f.querySelector('input[name="'+x[0]+'"]');if(!i){i=d.createElement('input');i.type='hidden';i.name=x[0];f.appendChild(i)}i.value=x[1]})}catch(e){}},true);
var of=w.fetch;if(!of||w.__caFetch)return;w.__caFetch=1;
w.fetch=function(u,o){var a=[].slice.call(arguments),c=false,form='',own=false;
try{c=new URL(typeof u==='string'?u:(u&&u.url)||'',w.location.href).pathname==='/api/contact'}catch(e){}
if(c&&o&&typeof o.body==='string'){try{var b=JSON.parse(o.body);if(b&&typeof b==='object'){own=!!b.ca_lead_event;delete b.ca_lead_event;b.ca_first=get(K1);b.ca_last=get(K2);b.form_page=w.location.href;form=b.form||'';a[1]=Object.assign({},o,{body:JSON.stringify(b)})}}catch(e){}}
var r=of.apply(w,a);
if(c&&!own)r.then(function(res){try{if(res&&res.status>=200&&res.status<300&&typeof w.gtag==='function')w.gtag('event','generate_lead',{form_name:form,send_to:'G-VZP336C3LB'})}catch(e){}},function(){});
return r}})(window,document);"""
TAG = '<script id="ca-src">' + JS.replace("\n", "") + '</script><script defer src="/_vercel/insights/script.js"></script>'

def fail(m):
    print("leadsrc_patch: " + m); sys.exit(1)

if "\u2014" in JS: fail("em dash in script")
pages = glob.glob(os.path.join(root, "**", "*.html"), recursive=True)
if not pages: fail("no html pages under " + root)
done = 0; missing = []
B_OLD = "body:JSON.stringify({form:'Blog audit (in-article)',"
B_NEW = "body:JSON.stringify({ca_lead_event:1,form:'Blog audit (in-article)',"
E_OLD = "ev('generate_lead',{form_location:'blog_inline'})"
E_NEW = "ev('generate_lead',{form_location:'blog_inline',form_name:'Blog audit (in-article)'})"
blogfix = 0
for p in pages:
    s = open(p, encoding="utf-8").read(); o = s
    if 'id="ca-src"' not in s:
        if "</head>" in s: s = s.replace("</head>", TAG + "</head>", 1)
        else: missing.append(p); continue
    if mode == "blog" and B_OLD in s:
        if E_OLD not in s: fail("blog inline form without its generate_lead call: " + p)
        s = s.replace(B_OLD, B_NEW).replace(E_OLD, E_NEW); blogfix += 1
    elif mode == "blog" and B_NEW in s:
        blogfix += 1
    if s != o: open(p, "w", encoding="utf-8").write(s)
    done += 1
if missing: fail("no </head> in " + ", ".join(missing[:5]))
bad = [p for p in pages if 'id="ca-src"' not in open(p, encoding="utf-8").read() or "/_vercel/insights/script.js" not in open(p, encoding="utf-8").read()]
if bad: fail("tracking missing on " + ", ".join(bad[:5]))
if mode == "main":
    h = open(os.path.join(root, "index.html"), encoding="utf-8").read()
    if "ca_first" not in h: fail("ca_first not on home")
if mode == "blog" and blogfix == 0: fail("blog inline form marker not found")
print("leadsrc_patch: tracking on %d pages (%s), blog inline forms tagged: %d" % (done, mode, blogfix))
