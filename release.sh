#!/bin/bash
# usage: release.sh TAG  — copy current site/preview build to site/ root (live)
set -e; cd /workspace/coronary-specs; T=$1
rm -rf site/data site/index.html site/sw.js site/favicon.svg
cp -r site/preview/data site/preview/index.html site/preview/sw.js site/preview/favicon.svg site/preview/manifest.webmanifest site/
sed -i "s/const P='cor-preview-',C=P+'\([^']*\)'/const P='cor-live-',C=P+'\1-$T'/" site/sw.js
sed -i "s/'Preview · pass '/'$T · pass '/" site/index.html
# Canonical / og:url / PWA paths must point at the domain root after promotion (not /preview/)
sed -i "s#https://coronary.cardiocrossreference.com/preview/#https://coronary.cardiocrossreference.com#g" site/index.html
python3 -c "import json;p='site/manifest.webmanifest';m=json.load(open(p));m['start_url']='/';m['scope']='/';open(p,'w').write(__import__('json').dumps(m,separators=(',',':'))+'\n')"
# Deploy gate: release stops (non-zero) if the promoted root build fails smoke tests; do not push on failure
python3 tools/site_gate.py site "" preview/ || { echo "ABORT: deploy gate failed on root build — do not push; restore with: git checkout -- site"; exit 1; }
