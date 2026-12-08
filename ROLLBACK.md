# ROLLBACK — Coronary Products and Accessories guide

Current known-good live state is tagged **`stable`** (also `stable-2026-10-14`). List tags: `git tag -l`.

Tags named `live-…` point at **gh-pages** commits (exactly what was live):
```bash
cd /workspace/coronary-specs
git fetch origin --tags
git push -f origin live-stable^{commit}:refs/heads/gh-pages      # or live-pre-hardening-2026-10-14, etc.
```
Then fix `site/` on master (e.g. `git checkout stable -- site && git commit -m "Rollback site"`) so the next publish doesn't re-push the bad build. Version tags (`v1.x`, `preview-passNN`) are master commits; to go live from one: `git subtree split --prefix site <tag> -b rb && git push -f origin rb:gh-pages && git branch -D rb`.

Verify: open https://ci.cardiocrossreference.com (refresh once), check the version/pass label in the header. If the Cloudflare site is not serving yet, also check the GitHub Pages copy at https://jeffmcd83.github.io/coronary-compare/.

---

## v1.29 (2026-12-07, cross-guide layout, UI only) → previous v1.28 (e8dcfe1; gh-pages 35067be)
```bash
cd /workspace/coronary-specs && git pull -q --rebase --autostash
git checkout v1.28 -- site app/template.html && git commit -qm "Rollback to v1.28 layout" && git push -q origin master
git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2
```
Fast path (exactly what was live before): `git push -f origin 35067be:refs/heads/gh-pages`, then fix master as above.

---

## v1.30 (2026-12-07, Privacy wording softened) → previous v1.29 (b68a6cc; gh-pages a050705)
```bash
cd /workspace/coronary-specs && git pull -q --rebase --autostash
git checkout v1.29 -- site app/template.html && git commit -qm "Rollback to v1.29" && git push -q origin master
git subtree split --prefix site -b g2 && git push -f origin g2:gh-pages && git branch -D g2
```
