# nami.sh

Nami Shah's portfolio and one-page CV. The site uses static HTML, CSS and JavaScript, with a Python 3.9+ build script. Node 22 runs the tests.

## Development

Run `npm ci` and `npm run dev` to build and preview at http://127.0.0.1:5173/.
Run `npm run build` after edits. Edit the project entries in `src/projects.json` and `src/studio.json`. The templates are in `src/build.py`.

## CV

Pages serves the reviewed file in `public/nami-shah-cv.pdf`. Cloudflare redirects https://cv.nami.sh/ to https://nami.sh/nami-shah-cv.pdf. The old CV URLs also open this file.

To edit the CV, update `scripts/cv.py`. Run `npm run pdf` with a Python environment containing ReportLab 4.4.10. The reviewed layout uses Arial on macOS. The Helvetica fallback may wrap differently. Inspect the regenerated PDF and commit it with the source.

## Deployment

Run `npm test` to build the site, check local links and verify the PDF text and page size. Pushing to `master` runs these checks and deploys only `dist/` to GitHub Pages.
