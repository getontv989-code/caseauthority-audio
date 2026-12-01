set -e
R=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/c14e9994bc50dd844652a52416130f07e1a67924
get(){ for i in 1 2 3 4; do if curl -fsSL "$R/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
get build/engine-2026-11-08.txz engine.txz fc7528cffa2cf2b8002ae1ed184ea67deeff3e61
get build/sister/brand-estate.txz brand-estate.txz 54f0721ae80e6deee8ee6925d44987ed84e1ccfd
python3 -c "import glob,tarfile;[tarfile.open(f).extractall() for f in sorted(glob.glob('*.txz'))]"
mkdir -p brands/estate/posts engine/.cache
get build/sister/estate/estate-planning-marketing-ideas.json brands/estate/posts/estate-planning-marketing-ideas.json ddb7fd837fe1b14d21de8ff46a8568745e934764
get build/sister/site-pinned.js engine/.cache/site.js 953b43503bed7ed465276d16778f4a526845f3d0
python3 engine/build.py brands/estate public
python3 engine/verify.py brands/estate public
get build/a11y_patch.py a11y_patch.py 8e28d9077a486ba8426f24f0905072fb40181f7c
python3 a11y_patch.py public
get build/sitename_patch.py sitename_patch.py 417b5e08f0c149b4e1ec05b48cb6d1ca9e630966
python3 sitename_patch.py public main
get build/sister/sister_split.py sister_split.py 47758394f930613a90a9de512a070908299ff431
python3 sister_split.py estate main
CT=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/10e34a2c2eb5cc8a5599931de54b76c372add796/build
for i in 1 2 3 4; do if curl -fsSL "$CT/contact_patch.py" -o contact_patch.py && [ "$(sha1sum < contact_patch.py | cut -c1-40)" = "1fd9991bb8ccb8b9f861f626ffef6d2cd4ef9447" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: contact_patch.py"; exit 1; }; sleep $((2**i)); done
python3 contact_patch.py public
SC=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/0a4c3e96f84063ea9611df261c8fdade047ebabf
sget(){ for i in 1 2 3 4; do if curl -fsSL "$SC/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
sget build/og/og-estate.png public/og-image.png e049514b7b3ad26880bf44f21270123f64327897
sget build/og/favicon-512.png public/favicon-512.png e29da379ee466f7a68bfc59724e77fc80684486c
sget build/schema_patch.py schema_patch.py 4d4e747c18dd9bc351de8b7d65ffaedb58292514
python3 schema_patch.py public estate main

N2=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/debb42f996ea7c34e4bb3b23a7391d55d21056bc/build
for i in 1 2 3 4; do if curl -fsSL "$N2/sitename2_patch.py" -o sitename2_patch.py && [ "$(sha1sum < sitename2_patch.py | cut -c1-40)" = "c85442c52955efbf4629cd74efeceace75adf642" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename2_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename2_patch.py public estate main

N3=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/a49ee18937be950d547611370c62bfe3f7cb26ca/build
for i in 1 2 3 4; do if curl -fsSL "$N3/sitename3_patch.py" -o sitename3_patch.py && [ "$(sha1sum < sitename3_patch.py | cut -c1-40)" = "229ee4d50cd6bada3bf149c7f1e013f66a4ed693" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename3_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename3_patch.py public estate
