set -e
R=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/30782a0c918c0197195116e44741260bbb83050c
get(){ for i in 1 2 3 4; do if curl -fsSL "$R/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
get build/engine-2026-11-08.txz engine.txz fc7528cffa2cf2b8002ae1ed184ea67deeff3e61
python3 -c "import glob,tarfile;[tarfile.open(f).extractall() for f in sorted(glob.glob('*.txz'))]"
mkdir -p brands/criminal/posts media
get build/sister/criminal/dui-lawyer-seo.json brands/criminal/posts/dui-lawyer-seo.json bd4297604ad0c41fface364a645a4a12885aad87
P=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/b62847a6c5bab77de803ce078aafe8891e89e2e4/build/sister/site-pinned.js
mkdir -p engine/.cache
for i in 1 2 3 4; do if curl -fsSL "$P" -o engine/.cache/site.js && [ "$(sha1sum < engine/.cache/site.js | cut -c1-40)" = "953b43503bed7ed465276d16778f4a526845f3d0" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: site-pinned.js"; exit 1; }; sleep $((2**i)); done
python3 engine/build.py brands/criminal public
python3 engine/verify.py brands/criminal public
A=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/e25e6ba7197edf7e3ada2c10b638e65aa18c198a/build
for i in 1 2 3 4; do if curl -fsSL "$A/a11y_patch.py" -o a11y_patch.py && [ "$(sha1sum < a11y_patch.py | cut -c1-40)" = "8e28d9077a486ba8426f24f0905072fb40181f7c" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: a11y_patch.py"; exit 1; }; sleep $((2**i)); done
python3 a11y_patch.py public
N=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/dc5b17a6be5822e0c6c98f1b2c72d15e610830f7/build
for i in 1 2 3 4; do if curl -fsSL "$N/sitename_patch.py" -o sitename_patch.py && [ "$(sha1sum < sitename_patch.py | cut -c1-40)" = "417b5e08f0c149b4e1ec05b48cb6d1ca9e630966" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename_patch.py public main
get build/sister/sister_split.py sister_split.py 47758394f930613a90a9de512a070908299ff431
python3 sister_split.py criminal main
HS=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/91085d0e1c03bb5b5107f260d19880ed0e2faa74/build
for i in 1 2 3 4; do if curl -fsSL "$HS/homeseo_patch.py" -o homeseo_patch.py && [ "$(sha1sum < homeseo_patch.py | cut -c1-40)" = "b5c5c85aa97c24ee68d732a90c4287c16d4a7989" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: homeseo_patch.py"; exit 1; }; sleep $((2**i)); done
python3 homeseo_patch.py public criminal
CT=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/10e34a2c2eb5cc8a5599931de54b76c372add796/build
for i in 1 2 3 4; do if curl -fsSL "$CT/contact_patch.py" -o contact_patch.py && [ "$(sha1sum < contact_patch.py | cut -c1-40)" = "1fd9991bb8ccb8b9f861f626ffef6d2cd4ef9447" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: contact_patch.py"; exit 1; }; sleep $((2**i)); done
python3 contact_patch.py public
SC=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/0a4c3e96f84063ea9611df261c8fdade047ebabf
sget(){ for i in 1 2 3 4; do if curl -fsSL "$SC/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
sget build/og/og-criminal.png public/og-image.png 6adff5f8c5580c443384175c2e00c6db323d7c5e
sget build/og/favicon-512.png public/favicon-512.png e29da379ee466f7a68bfc59724e77fc80684486c
sget build/schema_patch.py schema_patch.py 4d4e747c18dd9bc351de8b7d65ffaedb58292514
python3 schema_patch.py public criminal main

N2=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/debb42f996ea7c34e4bb3b23a7391d55d21056bc/build
for i in 1 2 3 4; do if curl -fsSL "$N2/sitename2_patch.py" -o sitename2_patch.py && [ "$(sha1sum < sitename2_patch.py | cut -c1-40)" = "c85442c52955efbf4629cd74efeceace75adf642" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename2_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename2_patch.py public criminal main

N3=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/a49ee18937be950d547611370c62bfe3f7cb26ca/build
for i in 1 2 3 4; do if curl -fsSL "$N3/sitename3_patch.py" -o sitename3_patch.py && [ "$(sha1sum < sitename3_patch.py | cut -c1-40)" = "229ee4d50cd6bada3bf149c7f1e013f66a4ed693" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename3_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename3_patch.py public criminal
