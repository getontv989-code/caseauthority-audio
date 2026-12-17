set -e
R=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/ac93625122b6a40da7f5c8c921dbee248ed5305c
get(){ for i in 1 2 3 4; do if curl -fsSL "$R/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
get build/engine-2026-11-08.txz engine.txz fc7528cffa2cf2b8002ae1ed184ea67deeff3e61
get build/sister/brand-estate.txz brand-estate.txz 54f0721ae80e6deee8ee6925d44987ed84e1ccfd
python3 -c "import glob,tarfile;[tarfile.open(f).extractall() for f in sorted(glob.glob('*.txz'))]"
mkdir -p brands/estate/posts engine/.cache media
get build/sister/estate/chatgpt-for-estate-planning-attorneys.json brands/estate/posts/chatgpt-for-estate-planning-attorneys.json 869f7d25bb43b2db26a3a5a240e6a75f4be1efc8
get build/sister/estate/attorney-advertising-rules-for-estate-planning-websites.json brands/estate/posts/attorney-advertising-rules-for-estate-planning-websites.json 0af90a0069c4a45316e9ced65a243d6ac910c244
get build/sister/estate/estate-planning-attorney-bio.json brands/estate/posts/estate-planning-attorney-bio.json d4fd14335d9587e96c5a735c096d14321c593db9
get build/sister/estate/linkedin-for-estate-planning-lawyers.json brands/estate/posts/linkedin-for-estate-planning-lawyers.json b28a4314f03f55fab698c7e41e66af675aef76ee
get build/sister/estate/estate-planning-law-firm-marketing-budget.json brands/estate/posts/estate-planning-law-firm-marketing-budget.json 733c6f4ae78dae0e78a2274cf240a10f6a0115b8
get build/sister/estate/small-law-firm-marketing.json brands/estate/posts/small-law-firm-marketing.json 25db9d075553c58e71823566124c17e5205b112a
get build/sister/estate/local-citations-for-estate-planning-attorneys.json brands/estate/posts/local-citations-for-estate-planning-attorneys.json 4e9ea0674dd329949f734a6470c2b0677c805b7f
get build/sister/estate/marketing-to-seniors-for-estate-planning-attorneys.json brands/estate/posts/marketing-to-seniors-for-estate-planning-attorneys.json d32c0e2e09c5946dd53419a8b60058c43ccaffc9
get build/sister/estate/estate-planning-website-design.json brands/estate/posts/estate-planning-website-design.json 86de742454bff44ba150c3ac1d83a57364f006e4
get build/sister/estate/estate-planning-keywords.json brands/estate/posts/estate-planning-keywords.json b6abb67af2940b512cee5a7427418f5d91ebf5ab
get build/sister/estate/legal-content-writing-for-estate-planning-firms.json brands/estate/posts/legal-content-writing-for-estate-planning-firms.json 93d29ce045a9a2b9dd128f91aa34bba346f89ae5
get build/sister/estate/website-redesign-seo-for-estate-planning-firms.json brands/estate/posts/website-redesign-seo-for-estate-planning-firms.json 399bea56057327e498b150803c6b646247ba4f05
get build/sister/estate/seo-vs-ppc-for-estate-planning-attorneys.json brands/estate/posts/seo-vs-ppc-for-estate-planning-attorneys.json 6700eb0db7707d82941aaee914c3b22da89eb7d3
get build/sister/estate/zero-click-searches-for-estate-planning-firms.json brands/estate/posts/zero-click-searches-for-estate-planning-firms.json b255635dd799e9744777a4b5548454ff6f66ebf2
get build/sister/estate/link-building-for-law-firms.json brands/estate/posts/link-building-for-law-firms.json 1ee921664bb1d76423dc31574b61d8795433cb54
get build/sister/estate/get-found-online-first-seo-for-estate-planning-attorneys.json brands/estate/posts/get-found-online-first-seo-for-estate-planning-attorneys.json 49100b943b7870bf3ba73634f887966fddea326f
get build/sister/estate/how-to-rank-in-google-ai-mode.json brands/estate/posts/how-to-rank-in-google-ai-mode.json 5c8854d7db8cc4be7a87c9bf7540d16f2e529985
get build/sister/estate/seo-retainer.json brands/estate/posts/seo-retainer.json abe2d9c92f9232c9cfc9c3436145d15c405693ee
get build/sister/estate/estate-planning-seminars.json brands/estate/posts/estate-planning-seminars.json 4b842f12d7f61af1d22cb550d289060e523db200
get build/sister/estate/martindale-av-rating.json brands/estate/posts/martindale-av-rating.json b1ded15d035f99665835e7dd41b04142677cd153
get build/sister/estate/how-to-get-estate-planning-clients.json brands/estate/posts/how-to-get-estate-planning-clients.json bb3f488cf26f64b1a74512976f887cbb4c769e5f
get build/sister/estate/estate-planning-marketing-ideas.json brands/estate/posts/estate-planning-marketing-ideas.json ddb7fd837fe1b14d21de8ff46a8568745e934764
get build/sister/site-pinned.js engine/.cache/site.js 953b43503bed7ed465276d16778f4a526845f3d0
python3 engine/build.py brands/estate public
python3 engine/verify.py brands/estate public
get audio_patch.py audio_patch.py 5d554d6f70574bb34021f19927023b5348d9ce54
get explainer_patch.py explainer_patch.py 80be00e262109e6da84b5f68451a22b7659d0604
get build/sister/sister_media.py sister_media.py 5252aee3fb4950cc6422c849778347e761a466a3
get build/sister/estate-manifest.json media/estate-manifest.json f9c7af0240ecd32e24269e4b06d5ac01bd69cd30
python3 sister_media.py estate public
get build/author_patch.py author_patch.py e23931704783e4d6cb30632349939080df7c93f3
python3 author_patch.py public
get build/sources_patch.py sources_patch.py f32120f9bf958c4a78a902967c8ceb279efe7e5d
get build/sources/estate.json sources.json b494def45e2f86ba92e9afd3a39d8140da8b7759
python3 sources_patch.py public sources.json
get build/sitename_patch.py sitename_patch.py 417b5e08f0c149b4e1ec05b48cb6d1ca9e630966
python3 sitename_patch.py public blog
get build/a11y_patch.py a11y_patch.py 8e28d9077a486ba8426f24f0905072fb40181f7c
python3 a11y_patch.py public
get build/sister/sister_split.py sister_split.py 47758394f930613a90a9de512a070908299ff431
python3 sister_split.py estate blog
get build/extras_patch.py extras_patch.py 5147a5a8a002fe279160accb74dcc71c2b80d8f0
get build/cta_patch.py cta_patch.py 9306e5c7ad7f250f017a4fd9ac836e7c23bf9339
python3 extras_patch.py public
python3 cta_patch.py public estate
SC=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/0a4c3e96f84063ea9611df261c8fdade047ebabf
sget(){ for i in 1 2 3 4; do if curl -fsSL "$SC/$1" -o "$2" && [ "$(sha1sum < "$2" | cut -c1-40)" = "$3" ]; then return 0; fi; sleep $((2**i)); done; echo "build input fetch failed: $1"; exit 1; }
sget build/schema_patch.py schema_patch.py 4d4e747c18dd9bc351de8b7d65ffaedb58292514
python3 schema_patch.py public estate blog
get build/fix1204_patch.py fix1204_patch.py 9f1a611f31cf65501e4cee0655080fb61d0dab91
python3 fix1204_patch.py public

N2=https://raw.githubusercontent.com/getontv989-code/caseauthority-audio/debb42f996ea7c34e4bb3b23a7391d55d21056bc/build
for i in 1 2 3 4; do if curl -fsSL "$N2/sitename2_patch.py" -o sitename2_patch.py && [ "$(sha1sum < sitename2_patch.py | cut -c1-40)" = "c85442c52955efbf4629cd74efeceace75adf642" ]; then break; fi; [ $i = 4 ] && { echo "build input fetch failed: sitename2_patch.py"; exit 1; }; sleep $((2**i)); done
python3 sitename2_patch.py public estate blog
