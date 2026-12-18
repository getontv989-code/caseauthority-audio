"""Remove the Obert tracker (Mash, 2026-12-18) from every HTML page.

Usage: python3 noobert_patch.py public
Run right after the base build (which still adds it via obert_patch.py).
Strips the exact snippet obert_patch.py inserts. Fails the build if any
page still has the snippet, key or obert.io afterwards
(not a bare "obert" check: names like Robert would false-fail).
"""
import os, sys

KEY = "ob_ZQNjBlDbYz_RsK9gr18Af1C2C0G7u6Vb"
SNIPPET = """<script>
(function(w,d){
  w._obert=w._obert||{};
  if(w._obert.loaded)return;
  w._obert.loaded=1;
  w._obert.siteKey='%s';
  var s=d.createElement('script');
  s.async=1;
  s.src='https://tracker.obert.io/tracker/v1/obert.js';
  d.head.appendChild(s);
})(window,document);
</script>""" % KEY

root = sys.argv[1] if len(sys.argv) > 1 else "public"
removed = 0
bad = []
for dp, _, fns in os.walk(root):
    for fn in fns:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dp, fn)
        s = open(p, encoding="utf-8").read()
        if SNIPPET in s:
            s = s.replace("\n" + SNIPPET, "").replace(SNIPPET, "")
            open(p, "w", encoding="utf-8").write(s)
            removed += 1
        if KEY in s or "obert.io" in s or "_obert" in s:
            bad.append(p)
if bad:
    print("noobert_patch FAILED, obert still in:", *bad[:20], sep="\n  ")
    sys.exit(1)
print("noobert_patch: removed from %d pages" % removed)
