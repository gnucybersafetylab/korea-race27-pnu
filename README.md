# 2027 RoboRacer PNU-HYUNSONG Championship

Standalone static site for **pnu27.roboracer.or.kr**, based on the 2026 menu/content structure and the supplied 2027 poster/application. All content is served without a build step or external JS/CSS dependency.

## Preview

From this folder:

```sh
python3 -m http.server 8270 --bind 127.0.0.1
```

Open http://127.0.0.1:8270/. For preview from the parent repository, serve the repository and open `/microsites/pnu27/`.

## Editing

Edit the fourteen HTML pages directly. Shared styles and interactions live in `assets/site.css` and `assets/site.js`. Navigation/footer markup is repeated: update it across all fourteen pages when needed. All local links are relative and work from both a folder preview and a standalone domain root.

- `assets/poster.png`: supplied official poster, unchanged.
- `downloads/2027-roboracer-application.hwp`: supplied original HWP, unchanged. Teams must fill it out and submit PDF with required documents.
- `assets/hero-autonomous-busan.png`: generated promotional art for the website; an imaginative Busan scene, not a venue photo. Generated with the built-in imagegen tool on 2026-12-11.
- `assets/favicon.png`: reused from the 2026 site.
- `CNAME`: standalone site custom domain, pnu27.roboracer.or.kr.

## Publish separately

1. Use **the contents of this folder** as the root of a separate static-site repository/artifact. Do not publish the parent repository root as pnu27.
2. For GitHub Pages, publish this artifact/repository and set its custom domain to `pnu27.roboracer.or.kr`. Include `CNAME` and `.nojekyll`.
3. In the DNS provider, create a CNAME record for `pnu27` pointing to the GitHub Pages account hostname `gnucybersafetylab.github.io` (no scheme or path). This assumes the new site is hosted under that GitHub account. Follow the host's custom-domain verification and HTTPS flow.
4. Confirm HTTPS, all fourteen pages, application download, mobile menu and contact links on the actual domain.
5. After the subdomain is live, change the main Korea site's 2027 event-card link in `race/index.html` from its preview path to `https://pnu27.roboracer.or.kr/`.

A nested `CNAME` alone does not register the new domain on the existing parent site. The parent `CNAME` for www.roboracer.or.kr is deliberately untouched. No remote repository, hosting, DNS or publication changes were made in this implementation.

## Content status

Dates, location, eligibility, organizers, awards, contact and registration deadline come from the supplied 2027 poster. Submission requirements and filename format come from the HWP application. The official 2027 detailed schedule, rules, stream and results remain pending. No 2026 participant list, personal details or results were copied.

## Languages

- Korean (default): `/`, `/registration.html`, and the other root pages.
- English: `/en/`, `/en/registration.html`, and corresponding English pages.
- Every page has a persistent 한국어 / English selector pointing to the same page in the other language. Navigation stays within the selected language.
- Edit both versions when changing event facts. Shared CSS, JavaScript, artwork and downloads are reused.
- The official poster and HWP form remain in Korean. English registration instructions explain the original Korean submission filename format; keep that literal format unchanged.
- Language-specific canonical and `hreflang` links target the intended pnu27 domain. No automatic language redirect is used, so shared links remain predictable.
