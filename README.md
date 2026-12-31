# 2027 RoboRacer PNU-HYUNSONG Championship

Standalone static site for **pnu27.roboracer.or.kr**, based on the 2026 menu/content structure and the supplied 2027 poster/application. All content is served without a build step or external JS/CSS dependency.

## Preview

From this folder:

```sh
python3 -m http.server 8270 --bind 127.0.0.1
```

Open http://127.0.0.1:8270/. This repository is the standalone site root.

For a public preview on the already allowed port 8200:

```sh
python3 -m http.server 8200 --bind 0.0.0.0
```

## Editing

The fourteen HTML pages (Korean + English) are generated from `tools/build_pages.py`, which holds the shared navigation, footer and page chrome; `tools/event_content.py` holds the rules and detailed timetable content. Edit that file and run `python3 tools/build_pages.py`; the output is plain static HTML committed to the repo (hosting needs no build). Shared styles and interactions live in `assets/site.css` and `assets/site.js`. All local links are relative and work from both a folder preview and a standalone domain root.

- `assets/poster.png`: supplied official poster, unchanged.
- `downloads/2027-roboracer-application.hwp`: supplied original HWP, unchanged. Teams must fill it out and submit PDF with required documents.
- `assets/hero-autonomous-busan.png`: generated promotional art for the website; an imaginative Busan scene, not a venue photo. Generated with the built-in imagegen tool on 2026-12-11.
- `assets/favicon.png`: reused from the 2026 site.
- `CNAME`: standalone site custom domain, pnu27.roboracer.or.kr.

## Repository and deployment

- Local folder: `/home/jin/hompages/org/korea-race27-pnu`
- GitHub repository: `gnucybersafetylab/korea-race27-pnu`
- Publishing source: `main` branch, `/` (root), GitHub Pages.
- Custom domain: `pnu27.roboracer.or.kr`
- DNS: CNAME host `pnu27` → `gnucybersafetylab.github.io.` (TTL 600).
- Enable Enforce HTTPS in GitHub Pages after DNS and certificate provisioning complete.
- The root `CNAME` and `.nojekyll` are included. No build step is required.

Normal updates:

```sh
git add <changed-files>
git commit -m "Describe the update"
git push origin main
```

This site was extracted from `gnucybersafetylab.github.io/microsites/pnu27` with its Git history preserved. The Korea homepage repository keeps the event link to `https://pnu27.roboracer.or.kr/`; it no longer hosts a duplicate site. Historical design documents under `docs/superpowers/` describe the original development layout; this README defines the current deployment structure. The 2026 site remains independently maintained in `../korea-race25-pnu`.

## Content status

Dates, location, eligibility, organizers, awards, contact and registration deadline come from the supplied 2027 poster. Submission requirements and filename format come from the HWP application. The rules revised 2026-12-28 and the supplied draft detailed schedule are published in Korean and summarized in English. Technical material is due January 17 (separate from the January 8 application deadline). The timetable remains explicitly marked as a draft; streams and results remain pending. Original HWP downloads are preserved unchanged. See `docs/2026-12-31-event-update/analysis.md` for the comparison and source notes. No 2026 participant list, personal details or results were copied.

## Languages

- Korean (default): `/`, `/registration.html`, and the other root pages.
- English: `/en/`, `/en/registration.html`, and corresponding English pages.
- Every page has a persistent 한국어 / English selector pointing to the same page in the other language. Navigation stays within the selected language.
- Edit both versions when changing event facts. Shared CSS, JavaScript, artwork and downloads are reused.
- The official poster and HWP form remain in Korean. English registration instructions explain the original Korean submission filename format; keep that literal format unchanged.
- Language-specific canonical and `hreflang` links target the intended pnu27 domain. No automatic language redirect is used, so shared links remain predictable.
