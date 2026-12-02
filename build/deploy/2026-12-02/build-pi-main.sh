set -e
G=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/c6697abc54b2bafb63701f83295b6ced0bc4cc61/build
get(){ for i in 1 2 3 4; do if curl -fsSL "$G/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
get linkedin_patch.py linkedin_patch.py 8536422960a92063341d267fc1077985f9a8e64a
for p in src/*.part00; do b=${p%.part00}; t=$(basename "$b" | sed "s#__#/#g"); mkdir -p "$(dirname "$t")"; cat "$b".part* > "$t"; done
python3 seo_patch.py
python3 speed_patch.py
python3 agent_patch.py
python3 hdr_patch.py
printf '\n' >> blog_pages.py
cat roi_post.py >> blog_pages.py
python3 site_patch.py
python3 fetch_assets.py
cp og-image.png static/og-image.png
echo "da4abd1980b460a6e4e14126e629bc355a5d1805  static/og-image.png" | sha1sum -c -
python3 build.py
grep -rIlE "5859402698|940-2698" public | xargs -r sed -i -e "s/(585) 940-2698/(838) 205-8892/g" -e "s/+1-585-940-2698/+1-838-205-8892/g" -e "s/+15859402698/+18382058892/g"
if grep -rIqE "585.{0,3}940.{0,3}2698" public; then echo "old phone number still present"; grep -rIoE ".{20}585.{0,3}940.{0,3}2698" public | head; exit 1; fi
python3 tags_patch.py
python3 og_patch.py
A=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/e25e6ba7197edf7e3ada2c10b638e65aa18c198a/build
for i in 1 2 3 4; do if curl -fsSL "$A/a11y_patch.py" -o a11y_patch.py && [ "$(sha1sum < a11y_patch.py | cut -c1-40)" = "8e28d9077a486ba8426f24f0905072fb40181f7c" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: a11y_patch.py"; exit 1; }; sleep $((2**i)); done
python3 a11y_patch.py public
python3 cache_patch.py
python3 linkedin_patch.py public
N=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/dc5b17a6be5822e0c6c98f1b2c72d15e610830f7/build
for i in 1 2 3 4; do if curl -fsSL "$N/sitename_patch.py" -o sitename_patch.py && [ "$(sha1sum < sitename_patch.py | cut -c1-40)" = "417b5e08f0c149b4e1ec05b48cb6d1ca9e630966" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename_patch.py public main
python3 split.py main
python3 verify.py main
test -s public/og-image.png
GP=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/ff4ed5dc42ec4e3d0b945f86e88e2d6600681732/build
for i in 1 2 3 4; do if curl -fsSL "$GP/guide_patch.py" -o guide_patch.py && [ "$(sha1sum < guide_patch.py | cut -c1-40)" = "7f70b5ff5a4128532c6c9d2f8f4fe555332e1cbc" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: guide_patch.py"; exit 1; }; sleep $((2**i)); done
python3 guide_patch.py public main
python3 positioning_patch.py public
HS=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/91085d0e1c03bb5b5107f260d19880ed0e2faa74/build
for i in 1 2 3 4; do if curl -fsSL "$HS/homeseo_patch.py" -o homeseo_patch.py && [ "$(sha1sum < homeseo_patch.py | cut -c1-40)" = "b5c5c85aa97c24ee68d732a90c4287c16d4a7989" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: homeseo_patch.py"; exit 1; }; sleep $((2**i)); done
python3 homeseo_patch.py public main
OV=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/6647dad2c247d678fee695ed66c520ba95020010/build
for i in 1 2 3 4; do if curl -fsSL "$OV/overlap_patch.py" -o overlap_patch.py && [ "$(sha1sum < overlap_patch.py | cut -c1-40)" = "219baaf90de8ad41f5e7d60490cf9394ae7b70be" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: overlap_patch.py"; exit 1; }; sleep $((2**i)); done
python3 overlap_patch.py public main
CT=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/10e34a2c2eb5cc8a5599931de54b76c372add796/build
for i in 1 2 3 4; do if curl -fsSL "$CT/contact_patch.py" -o contact_patch.py && [ "$(sha1sum < contact_patch.py | cut -c1-40)" = "1fd9991bb8ccb8b9f861f626ffef6d2cd4ef9447" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: contact_patch.py"; exit 1; }; sleep $((2**i)); done
python3 contact_patch.py public
OB=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/4384393b23ba45ae8d6e0fafc9d76379df1e4204/build
for i in 1 2 3 4; do if curl -fsSL "$OB/obert_patch.py" -o obert_patch.py && [ "$(sha1sum < obert_patch.py | cut -c1-40)" = "db0b7e21841c396749b490dc1cf21cbe6252f83c" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: obert_patch.py"; exit 1; }; sleep $((2**i)); done
python3 obert_patch.py public
SC=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/0a4c3e96f84063ea9611df261c8fdade047ebabf
sget(){ for i in 1 2 3 4; do if curl -fsSL "$SC/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
sget build/schema_patch.py schema_patch.py 4d4e747c18dd9bc351de8b7d65ffaedb58292514
python3 schema_patch.py public pi main

N2=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/debb42f996ea7c34e4bb3b23a7391d55d21056bc/build
for i in 1 2 3 4; do if curl -fsSL "$N2/sitename2_patch.py" -o sitename2_patch.py && [ "$(sha1sum < sitename2_patch.py | cut -c1-40)" = "c85442c52955efbf4629cd74efeceace75adf642" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename2_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename2_patch.py public pi main
