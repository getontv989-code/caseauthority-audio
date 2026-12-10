#!/usr/bin/env python3
"""2026-12-10: regenerate the 4 blog build scripts from build/deploy/2026-12-09.
New repo commit, every get-line sha recomputed, the 4 new posts added.
usage: genbuild.py <commit> <outdir> [local]"""
import sys, re, hashlib, os
REPO = '/home/user/repo'
BASE = f'{REPO}/build/deploy/2026-12-09'
commit, out = sys.argv[1], sys.argv[2]; local = len(sys.argv) > 3
sha = lambda p: hashlib.sha1(open(os.path.join(REPO, p), 'rb').read()).hexdigest()
NEW = {'pi': 'posts__z28-how-to-vet-a-law-firm-marketing-agency.py',
       'criminal': 'how-much-does-seo-cost-for-criminal-defense-lawyers', 'divorce': 'how-much-does-a-family-law-firm-website-cost',
       'estate': 'estate-planning-law-firm-marketing-budget'}
os.makedirs(out, exist_ok=True)
for b in ['pi', 'criminal', 'divorce', 'estate']:
    s = open(f'{BASE}/build-{b}-blog.sh').read()
    pre = 'build/' if b == 'pi' else ''
    var = 'B' if b == 'pi' else 'R'
    res = []; added = False
    for ln in s.split('\n'):
        if ln.startswith(var + '=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/'):
            ln = f'{var}=' + ('file://' + REPO + ('/build' if b == 'pi' else '') if local else f'https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/{commit}' + ('/build' if b == 'pi' else ''))
        m = re.match(r'^get (\S+) (\S+) ([0-9a-f]{40})$', ln)
        if m:
            name, dest, _ = m.groups()
            if not added:
                if b == 'pi':
                    n = NEW['pi']; res.append(f'get {n} src/{n}.part00 {sha("build/" + n)}')
                else:
                    p = f'build/sister/{b}/{NEW[b]}.json'
                    if name.startswith(f'build/sister/{b}/'):
                        res.append(f'get {p} brands/{b}/posts/{NEW[b]}.json {sha(p)}')
                    else:
                        res.append(ln); continue
                added = True
            ln = f'get {name} {dest} {sha(pre + name)}'
        res.append(ln)
    assert added, b
    open(f'{out}/build-{b}-blog.sh', 'w').write('\n'.join(res))
    print(b, 'ok')
