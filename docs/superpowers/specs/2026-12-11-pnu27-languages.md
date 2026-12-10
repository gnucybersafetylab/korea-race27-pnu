# PNU27 language separation

User requested separate Korean and English pages with a language choice. Korean remains at the existing root, English uses /en/ with matching paths. All seven pages are mirrored, with shared artwork, CSS, JavaScript and source downloads. Language choices are visible outside the mobile menu and preserve the current page. Navigation stays within the selected language. No automatic locale redirect.

All UI, editorial content, accessibility labels and copy-button feedback are localized. Official event/brand names remain unchanged. The original Korean application, poster and submission filename literals are preserved and explained in English. Canonical and reciprocal hreflang links identify each version.

## Validation
- 14 HTML pages; 212 local links/assets/fragments resolve, including reciprocal switches for every page.
- Live browser checks on port 8200: Korean and English homepage at 320px, 375px and 1280px; language switch visible with no horizontal overflow.
- All 14 pages checked at mobile width without horizontal overflow.
- English menu navigation stays English; English timeline → Korean timeline → English timeline verified.
- English manual-copy feedback verified on HTTP where clipboard API is unavailable.
- Read-only independent reviewer found no important issues in translations, references, language-switch paths or metadata.
