# romgutman.com

Open `dist/index.html` directly to review the two-page website, including the PDF. The static files are built with Astro and use relative links. The browser requires no external assets or JavaScript.

## Development

Use Node 22.12+ or Node 24 with npm. Run `npm ci`, then `npm run dev`. Run `npm run check && npm run build` before committing. The generated `dist` directory is ignored by Git.

## Editing

- Homepage, consulting note and LinkedIn profile — `src/data/content.json`. The headline is in `src/pages/index.astro`.
- Research — `src/data/publications.json`. Keep IDs unique. Set a numeric `selected` rank on featured papers. The full list is grouped by type, then sorted by year. Project references use the same IDs.
- Portrait and styles — `public/images/rom-photo.webp` and `public/styles.css`.
- CV — edit `cv/Rom-Gutman-CV.tex`. Run `python3 scripts/papers.py` to refresh `cv/papers.tex` from the website. Compile both together with XeLaTeX or use `cd cv && tectonic Rom-Gutman-CV.tex && cp Rom-Gutman-CV.pdf ../public/`. Check pagination before committing. The included PDF uses Liberation Serif and Sans. Other font installations may change line breaks.
- To regenerate an optional single-file review copy after building, run `python3 scripts/review.py`. It combines the two pages and embeds the PDF as a download. Use the separate production pages for hosting.

## GitHub Pages

The included workflow builds and deploys on pushes to main or manual dispatch when Pages is configured. Keep it disabled while reviewing content. For launch, use GitHub Actions as the Pages source and set romgutman.com in the repository’s Pages settings. Configure DNS and HTTPS separately. The custom domain appears in astro.config.mjs, public/CNAME and public/sitemap.xml.
