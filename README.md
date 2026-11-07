# Historical Sources & Texts — Portable Research Archive

A portable, static primary-source reference library for historical and theological research articles. The public site is ordinary HTML, JSON, CSS, and JavaScript, with no database, build framework, paid service, or provider-specific API.

## Editorial preservation rule — mandatory

**Archive only author-approved FINAL passes and later technical versions that preserve their editorial content.** Unfinished drafts, rejected revisions, and pre-final research manuscripts must not be preserved as complete articles or shown in the independent-site catalog. Approved final passes are identified explicitly in `articles/records/*/publication.json`; new publications must declare approval via `articles/inbox/<slug>/publication.json`. The automated build validates this rule and checks that technical changes do not alter the article's prose. Source URLs discovered in earlier research may be kept separately as unendorsed research leads without storing those unapproved article drafts. See `ARTICLE_ARCHIVING.md`.

## Publication status — important

**Current build: first automation-enabled release (not the entire recovered corpus).** Eleven curated source records; six contain verbatim English texts of the expressly designated primary-source units (Laodicea Canons XVI and XXIX; Origen, *On Prayer* §32; Caesar, *Gallic War* VI.16; Gregory I, *Register* XI.76 and XIII.1). Five additional source records are linked pending complete English transcription. The library indexes references in the two current approved final-facing article editions; earlier research also yielded 144 URL-only leads, retained separately without retaining rejected article drafts. Candidate URLs are not all certified primary sources.

The archive preserves English editions separately from original-language documents, historical epitomes, and later commentary. New sources may be cited freely in any article regardless of whether they are in the library. Full-text republication follows edition, quotation, and rights review, using the already-linked English edition rather than any independent retranslation. The `article-integrations/` folder contains amended copies of the already approved articles; these copies retain existing arguments, navigation, and archival figures and add contextual links to the library.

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
- `research/`: legacy URL-only research leads and an audit CSV; full approved article HTML is under `articles/records/`.

No copyrighted modern work should be inserted in full without reproduction permission. Keep the GitHub repository private while determining rights and final editorial review. Copy the repository and static `site/` directory to any static file host if Cloudflare is replaced.

## English-edition fidelity (mandatory)

Readers receive full historical primary-source passages in English, reproduced word-for-word from identified editions. Never publish an independent, reconstructed, or AI-generated "working translation" in the public full-text reader. An ancient Greek/Latin source being public domain does not make a modern English translation free to reproduce. The original-language text may be a supplementary witness, not a substitute for verified published English.

`python3 scripts/build_library.py` rejects any record marked complete unless its `review_status` is `verified_english_edition`, its English edition metadata establishes a named published edition, and its `verified_against_source` flag is true. The JSON in `sources/*/metadata.json` is canonical; `site/` is generated output. Update both by running the build, commit both, and redeploy to Cloudflare.

The Canon XXIX record reproduces the canon and Ancient Epitome as distinct historical text layers. Balsamon's commentary is separately linked for the moment rather than silently omitted or attributed to the canon. The Canon XVI record currently reproduces the verified canon alone; full notes remain linked pending separate transcription.

## Edition expansion and article connectors (v2)

Four further complete designated passages have been ingested from identified English-language historical witnesses: Origen *On Prayer* §32 (William A. Curtis), Caesar *Gallic War* VI.16 (McDevitte–Bohn, 1869), Gregory I *Register* XI.76 (Barmby, 1898), and Gregory I *Register* XIII.1 (Barmby, 1898). Additional authors are indexed as **pending** until complete, legally reproducible, edition-specific English texts can be checked. The technical editions in `article-integrations/` add source-viewer controls to the final approved articles; their narrative prose and figures were preserved. Copy each corresponding `.txt` file verbatim into the Square Story Embed Code section. The public GitHub/Cloudflare site must be updated before replacing the current published article embeds.

Run `python3 scripts/verify_english_editions.py` before `python3 scripts/build_library.py`. Cloudflare Pages serves prebuilt `site/` without a build step. For source viewer activation on a published Square site, external scripts must be permitted by the Embed Code section. Every source citation has an ordinary archive URL as fallback.

## Upgrading an older GitHub checkout

An earlier prototype included a `research/imports/` folder containing pre-final manuscripts. That folder is retired. The GitHub Actions workflow runs `scripts/prune_legacy_drafts.py` and commits its removal so old editorial drafts will not persist as current repository files. The historical Git commits that previously contained those files remain in Git history unless the repository's history is explicitly rewritten; this package does not rewrite history. The research source leads are retained separately as a URL-only inventory. The ZIP of earlier approved final passes is retained under `articles/private-review/` and is **not publicly displayed through Cloudflare**. Keep GitHub itself **private** if those ZIPs must be confidential.

To activate the automation, ensure the `.github/workflows/archive-pipeline.yml` file is committed on `main` and **Settings → Actions → General → Workflow permissions** permits read and write operations. The automation runs when approved article or source files change. Without that permission, validation can run but saving generated outputs back to GitHub may be blocked. The current Cloudflare Pages Git integration then deploys the generated `site/` files; no new Cloudflare project is needed.


## Current-only emergency archive (final release policy)

The independent-site index contains **exactly two current reader-facing articles** at initial release: *Halloween, Part I* and *Sunday Worship, Part III*, each with all approved technical source-viewer improvements. The earlier approved final versions are stored only as ZIP files under `articles/private-review/<slug>/` for private editorial review, and have no public HTML reading pages or independent-site navigation links. No rejected editorial draft is included as an article archive. **Keep this GitHub repository private if the reference ZIPs must remain private**; their location outside Cloudflare's `site/` is not a GitHub access control.

GitHub Actions validates and regenerates the catalog when new approved article HTML is committed under `articles/inbox/`, updates the independent-site build, and pushes generated files to `main`. Cloudflare Pages then redeploys automatically using the existing blank build command and output directory `site`. The article's Square Story must still be published via Square's editor; the scraper cannot guarantee recovery of a Story's authoring HTML. See `ARTICLE_ARCHIVING.md`.

## Newly automated English-edition intake

GitHub Actions runs `scripts/capture_english_witnesses.py` for curated pending
sources on source changes and each Sunday. It retrieves available linked English
texts and stages a non-public evidence capture under
`research/english-witness-candidates/` when rights permit. Retrieval failures
are logged and never block article publication. These records are **candidates**, not
verified full-text documents. For any source, compare the designated passage
against its identified English edition, check original notes and translation
rights, then approve its canonical `sources/<id>/metadata.json` record.
The tool NEVER re-translates and NEVER promotes a candidate automatically.

`python scripts/verify_english_editions.py` now also enforces a SHA-256
integrity fingerprint for the currently complete text sections. Fingerprints
detect post-approval edits but do not independently prove the initial English
transcription's fidelity.

## Current citation-popup automation and recovery snapshot (November 7, 2026)

This local release adds `scripts/route_article_source_links.py` to **every approved-article build**. It scans article-body links and the bibliography, recognizes historical text witnesses (including URL-encoded Cassius Dio Book XXXVII variants), preserves each original hyperlink and its visible label, and attaches `data-hsl-source` to eligible **article-body** historical citations. The closing bibliography keeps its ordinary external links. Unknown historical texts receive explicit **linked, not-yet-transcribed** records, never AI-translated or unverified full text. The `scripts/prepare_image_fallbacks.py` pass normalizes one demonstrably invalid Wikimedia thumbnail host and provides alternate Commons endpoints; it does **not** certify that remote photos load. The separate image QA inventory flags every non-mirrored image. Weekly scheduled Actions source link monitoring is invoked through `build_all.py` when `GITHUB_EVENT_NAME=schedule`; the witness-capture job is batched at 8 remote sites per run to protect free-tier minutes.

At this release: **2 final-only active articles; 330 hyperlink occurrences; 81 popup-enabled historical article-body links; 154 distinct external reference URLs; 61 source records (6 complete designated English passages, 55 linked/pending); 13 original documentary images (2 embedded, 11 remote/unverified)**. Exact counts will change as the corpus expands. Do not equate 61 records with 61 fully deposited works. Automated tests pass, but real Square Story popup behavior and 11 externally hosted figures remain subject to published-page checks. The source popup prototype was independently user-approved; corrected Story embeds have **not** yet been published or visually approved.

**Disaster-recovery master document:** `PROJECT_RECOVERY_AND_RESUMPTION.md` (private handoff—never deployed in `site/` or `independent-site/`). Keep a separately downloaded copy. The updated `theological-blog-publication` skill includes the same detailed handoff as `references/hoihcc-project-recovery.md`.

**GitHub Actions update required:** The repository workflow's final `git add` command must include `sources` and `article-integrations` alongside the previously staged directories, otherwise new canonical linked-source metadata and newly generated Square snippets will not be committed. A replacement complete workflow YAML is provided with this release. Do not assume a GitHub Actions green check proves rights review or that externally hosted images loaded on Square.
