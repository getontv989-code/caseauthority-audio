"""Add the Obert tracker (Mash, 2026-12-02) to the <head> of every HTML page.

Usage: python3 obert_patch.py public
Idempotent. Fails the build if any HTML page ends up without exactly one copy.
Run before schema_patch / sitename2_patch (those stay last).
"""
import os, re, sys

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
head_re = re.compile(r"<head(\s[^>]*)?>", re.I)
done = skipped = 0
bad = []
for dp, _, fns in os.walk(root):
    for fn in fns:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(dp, fn)
        s = open(p, encoding="utf-8").read()
        if KEY not in s:
            m = head_re.search(s)
            if not m:
                bad.append(p + " (no <head>)")
                continue
            s = s[:m.end()] + "\n" + SNIPPET + s[m.end():]
            open(p, "w", encoding="utf-8").write(s)
            done += 1
        else:
            skipped += 1
        n = s.count(KEY)
        hi = s.lower().find("</head>")
        if n != 1 or (hi != -1 and s.find(KEY) > hi):
            bad.append("%s (count %d)" % (p, n))
if bad:
    print("obert_patch FAILED:", *bad[:20], sep="\n  ")
    sys.exit(1)
print("obert_patch: added to %d pages, %d already had it" % (done, skipped))
