# Historical Sources & Texts — Portable Archive (Prototype v1)

A portable, static primary-source reference library for historical and theological research articles. The public site is ordinary HTML, JSON, CSS, and JavaScript, with no database, build framework, paid service, or provider-specific API.

## Publication status — important

**Prototype, not a completed scholarly transcription corpus.** The five curated source records have linked editions and provenance notes. Two contain **verbatim English texts from an identified public-domain historical English edition** (Laodicea canons XVI and XXIX, with the extent and status of accompanying notes stated precisely). The provisional working renderings of Origen and Caesar have been removed from public reading pages and marked **English full text pending verification**. Gregory I's letter remains **full text pending**. Do not represent any record labeled `complete` as a complete book unless its title and passage are specifically restricted to that section or canon. The `research/imports/` folder is the user's previous article drafts, included for historical audit and deduplication; it is not intended to be the published library.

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

## English-edition fidelity (mandatory)

Readers receive full historical primary-source passages in English, reproduced word-for-word from identified editions. Never publish an independent, reconstructed, or AI-generated "working translation" in the public full-text reader. An ancient Greek/Latin source being public domain does not make a modern English translation free to reproduce. The original-language text may be a supplementary witness, not a substitute for verified published English.

`python3 scripts/build_library.py` rejects any record marked complete unless its `review_status` is `verified_english_edition`, its English edition metadata establishes a named published edition, and its `verified_against_source` flag is true. The JSON in `sources/*/metadata.json` is canonical; `site/` is generated output. Update both by running the build, commit both, and redeploy to Cloudflare.

The Canon XXIX record reproduces the canon and Ancient Epitome as distinct historical text layers. Balsamon's commentary is separately linked for the moment rather than silently omitted or attributed to the canon. The Canon XVI record currently reproduces the verified canon alone; full notes remain linked pending separate transcription.
