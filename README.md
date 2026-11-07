# Historical Sources & Texts — Portable Archive (Prototype v1)

A portable, static primary-source reference library for historical and theological research articles. The public site is ordinary HTML, JSON, CSS, and JavaScript, with no database, build framework, paid service, or provider-specific API.

## Publication status — important

**Prototype, not a completed scholarly transcription corpus.** The five curated source records have linked editions and provenance notes. Four contain **provisional independent English working renderings** of explicitly designated passages, not fully collated critical translations; they need source-by-source review against original texts before being presented as authoritative. Gregory I's letter is cataloged but **full text pending**. Do not represent any record labeled `complete` as a complete book unless its title and passage are specifically restricted to that section or canon. The `research/imports/` folder is the user's previous article drafts, included for historical audit and deduplication; it is not intended to be the published library.

The external-reference ledger currently includes links from three manuscript versions of *Sunday Worship* and *Halloween*. These are **link candidates**, not all verified historical primary sources; they include scholarship and unrelated links. The archive does not claim to have recovered all prior article iterations.

## GitHub repository setup

1. Create a repository named `historical-primary-source-library` (private while reviewing original research and rights).
2. Extract this ZIP on your computer.
3. In GitHub, open the repository and select **Add file → Upload files**; upload the **contents** of this folder, including `site/`, `sources/`, `data/`, `scripts/`, `research/`, `README.md`. The repository root must directly contain `site/index.html`, not `Historical_Primary_Source_Library_v1/site/index.html`.
4. Commit the files to the `main` branch.

## Cloudflare Pages — Git deployment (not a Worker deployment)

From Cloudflare: **Workers & Pages → Create application → Pages → Connect to Git**; select the GitHub repository.

- Project name: `historical-primary-source-library`
- Production branch: `main`
- Framework preset: **None**
- Build command: **leave blank**
- Build output directory: `site`
- Root directory: **repository root**, or leave default
- Deploy: **Save and Deploy**

The public URL should take the form `https://historical-primary-source-library.pages.dev` (if that name is available; use the actual URL given by Cloudflare).

## Local preview

From the repository root, run:

```sh
python3 -m http.server 8000 --directory site
```

Visit `http://localhost:8000/` to explore the catalog; `http://localhost:8000/popup-demo.html` demonstrates the source reader. Browser fetches require a local server or a deployed site, not `file://`.

## Build from sources

Run `python3 scripts/build_library.py` (requires `beautifulsoup4`) to regenerate the catalog, source reading pages, and article reference ledger from the JSON metadata and imported HTML manuscripts. The committed `site/` directory is already built and can deploy without Python.

## Reader integration

- Library landing page: `/`
- Demonstration: `/popup-demo.html`
- Individual source page: `/source/{source-id}/`
- Source JSON: `/data/sources/{source-id}.json`
- Popup script: `/assets/source-popup.js`
- Example snippet for a Square article (replace `YOUR_PAGES_DOMAIN`):

```html
<a data-hsl-source="origen-on-prayer-32" href="https://YOUR_PAGES_DOMAIN/source/origen-on-prayer-32/">Read complete source</a>
<script src="https://YOUR_PAGES_DOMAIN/assets/source-popup.js" defer></script>
```

The script loads JSON dynamically. Its source viewer's embedded operation, security policy, and focus behavior must be tested on a **published Square Online test page** before roll-out. The permanent source page link is a fallback. Cloudflare Pages `_headers` grants CORS access for the public JSON. Do not paste a third-party iframe that cannot be embedded.

## Portability and rights

- `sources/*/metadata.json`: canonical curated sources, translations, rights and provenance notes.
- `data/`: article manuscripts, citations, and external-source inventories.
- `site/`: ready-to-host static output.
- `scripts/`: reusable generation workflow.
- `research/`: original imported articles and audit CSV.

No copyrighted modern work should be inserted in full without reproduction permission. Keep the GitHub repository private while determining rights and final editorial review. Copy the repository and static `site/` directory to any static file host if Cloudflare is replaced.
