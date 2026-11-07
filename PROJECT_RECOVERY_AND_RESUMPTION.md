# HOIHCC HISTORICAL PUBLICATION & PRIMARY SOURCE ARCHIVE
## Catastrophic-recovery master prompt and complete project handoff
**Snapshot date:** 7 November 2026 (America/Los_Angeles)
**Recovery classification:** PRIVATE PROJECT HANDOFF — do not publish this dossier as part of the public `site/` or `independent-site/` output.
**Use:** Copy the **MASTER RESUMPTION PROMPT** and this entire dossier into a new ChatGPT conversation if the prior thread, workspace, GitHub setup context, or skill state becomes unavailable. Attach the latest complete repository ZIP, validated `skill.zip`, and approved final article HTMLs when available.

---

# MASTER RESUMPTION PROMPT — COPY FROM HERE INTO A NEW CONVERSATION

You are taking over my long-running **HOIHCC theological and historical research publication** and **Historical Sources & Texts** infrastructure project after a possible catastrophic context failure. Read the entire attached/embedded recovery dossier, inspect the currently installed `theological-blog-publication` skill and its reference files, and inspect the latest GitHub-ready repository release **before changing anything**. Do not ask me to restate settled decisions. The project is scholarly, publication-facing, evidence-first, monochrome, and designed to be free of vendor lock-in. My Square Online site is at **https://www.hoihcc.org/**, its searchable historical library page is **https://www.hoihcc.org/historical-sources**, and the Cloudflare Pages repository-backed library is **https://historical-primary-source-library.pages.dev/**. The GitHub repository is named **historical-primary-source-library**; verify its actual owner from GitHub rather than assume the account or organization name.

**Project objective.** Continue developing a complete, portable, version-controlled historical source library, accurate English full-text primary source popups embedded in article prose, and secure copies of my *approved final* articles as both Square-compatible snippets and independent complete HTML pages. New historical research and citations must never be limited by the existing library, a fixed source count, copyright clearance timing, or how often a deploy is needed. The library follows research; research never follows library availability. All new articles must pass an exhaustive hyperlink, figure, and source edition audit, and be archived through the GitHub automation after explicit final approval. The final bibliography may retain ordinary external links or links back to passages; **primary historical documents linked within the ARTICLE BODY must open a source-reading modal**, with original external edition links preserved inside it. A source not yet lawfully or verifiably reproduced must open a truthful bibliographic popup with its actual edition link, NEVER a fabricated 'complete' text.

**Strict content fidelity.** Preserve ALL existing final article prose, arguments, quotations, figures, captions, bibliography, document anchors and source links unless I explicitly approve a substantive revision. The article design is nineteenth-/early-twentieth-century scholarly publication style: **pure white and black only**, **Old Standard TT** body, **Cormorant Garamond** titles/headings, scoped CSS, responsive. The prose standard is affirmative original evidence → documented actions → significance → logically justified theological inference, with no ghost rebuttals, imaginary objections, institutional-authority apologetics, authorial process commentary, gratuitous qualifications or repetitive documentary recaps. Do not transfer one article's specific thesis into another. Complete historical primary source texts shown to readers MUST be **verbatim from an identified published ENGLISH translation** or English original; **never create independent, softened, modernized, composite, or AI working translations**. Preserve the exact edition's significant wording, paragraph divisions, epitome/commentary distinctions, annotations and source attribution. Greek, Latin, Hebrew or other source-language texts are optional supplementary evidence, NOT a substitute for English.

**Final-only archival rule.** In the independent emergency website, show **exactly the latest approved final-facing, technically complete edition per article**, not drafts, intermediary prose revisions, or multiple public copies. Earlier *approved* finals may be ZIP-compressed under private editorial review; rejected/pre-final drafts must not be promoted to the approved article archive. Keep the portable emergency website UNPUBLISHED by default; it can later be hosted free on Cloudflare Pages, GitHub Pages where eligible, or another static host. Do not confuse files outside `site/` with private GitHub access: if the GitHub repository is public, files outside the deployed site can still be downloaded from GitHub. Ideally keep the repository private if private-review ZIPs are stored there; check its actual visibility.

**Current operational truth.** A user-verified GitHub Actions workflow ran successfully, automatically committed archival changes to `main` as **167f31f**, and Cloudflare Pages subsequently deployed that exact commit successfully. The standalone **popup demo worked and I approved its appearance**. HOWEVER an attempted integration into the two *Square Story* articles was defective: **some photographs/archival images were broken or missing**, only approximately TEN added context links were popup-enabled, and many existing primary-source links in article prose still opened external websites. In particular, **Cassius Dio, Roman History, Book XXXVII, §18–19**, linked at `https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cassius_Dio/37%2A.html` (also encoded/unencoded `37*.html` variants), must open the popup in the relevant chapter (e.g. chapter V in Sunday Worship). This article-link and image repair is the immediate unfinished priority. Do not claim either live Square article is corrected or fully verified until actually tested there. Do not accidentally replace the current approved articles with outdated copies or a link-only shell.

**Immediate tasks on resumption.** (1) Inspect local/GitHub release; compare the latest approved source HTML, current Square embed and current release. (2) Full audit of EVERY `<a>` and plain primary URL in article body and bibliography; classify body vs bibliography vs navigation vs image attribution vs secondary scholarship; normalize multiple URLs of the same edition; create exact article↔chapter↔source mapping. (3) Implement automatic popup routing for EVERY eligible body-text primary source, including previously existing links, with verified full English text where actually licensed and checked or a truthful bibliographic fallback. Keep existing href as no-JS fallback and keep direct external link inside modal. (4) Repair ALL broken images with rights-aware reliable media, preserving caption, provenance, aspect ratio and substantive figures; inventory those requiring legal local mirroring. (5) Verify 320/360/430/768/1200 px, keyboard/Escape/focus/scroll return, figure loading, bibliography exception, source JSON CORS, and preservation of original article prose. (6) Integrate scanner and mandatory release QA gates into the GitHub Actions workflow for all newly approved articles. (7) Update the complete `theological-blog-publication` skill as needed; validate and repackage **whole** skill as `skill.zip`. (8) Deliver deployable GitHub package, complete standalone HTML editions, matched Square embed `.txt` files, audit reports and independent offline backup, with honest operational status and exact upload steps. Do not promise to perform work asynchronously. If an app connector cannot publish directly, prepare usable files and say explicitly which account-level actions remain with me.

**Publication distinction.** The live Cloudflare `site/` contains the document library, not the independent emergency article website. The latter resides outside the Cloudflare Pages build directory and is unpublished by design. Square Story embeds are scoped HTML fragments (`<style>` + one `<article>`), WITHOUT `<html>`, `<head>`, `<body>`, doctype or meta tags; deliver exact matching `.txt` sources. Standalone emergency articles MUST use complete HTML documents and portable local routes; fonts may load from Google with Georgia fallback. Set Square Embed Code section alignment LEFT to avoid clipping despite centered title styles inside the article.

**Security/rights.** No credentials in repository/dossier. Original linked English editions should be used, not retranslations. Ancient primary works' public-domain status does not automatically clear modern English translations; attribute exact printed English edition, translator/editor/year, scope and rights. When rights or completeness remain uncertain, leave the source in the catalog and keep its external link or transparent popup; never omit it from research. Check copyright and license on full-resolution imagery before local mirroring. Preserve source URLs, retrieval dates, sha256 fingerprints and rights notes. Periodically export portable ZIP and ideally a full Git bundle and independent local/Drive backups. Beware that merely zipping files is not a complete version-control backup without a Git bundle.

**Evidence-first epistemology.** For religious-historical claims, prove historical actions using sources, then apply the particular article's stated Hebraic covenantal scriptural standard where appropriate. For *Sunday Worship, Part III*, evaluate historical Sunday observance against the seventh-day commandment; never treat ecclesiastical popularity, decrees or claimed authority as scriptural proof. For *Halloween, Part I*, preserve its distinct historical corpus and normative premises. Preserve disagreements and genuine limits only when materially relevant; don't invent apologetic objections. No invented citations, invented text, or hidden paraphrases.

**Recovery discipline.** Consult detailed inventory and timeline below. Validate actual paths, hashes, current repo status and published URLs before claiming success. Do not assume that successful GitHub CI means original English witness text has been independently compared, or that Cloudflare success implies Square Story popups/images work. Distinguish historical text already verified, candidate retrieved, linked pending transcription, and right-to-republish unresolved. Ask at most one genuinely essential missing detail; otherwise work from existing records and provide complete deliverables. Always package skill updates with skill-creator instructions, validate, and link the ZIP.

# END MASTER RESUMPTION PROMPT

---

# DETAILED CONTEXT DOSSIER

## A. Identity, site, infrastructure and URLs

- Project/publisher: HOIHCC theological and historical articles and supporting Historical Sources & Texts archive.
- Existing Square Online public site: `https://www.hoihcc.org/`.
- Dedicated Square standard (NOT Story) library page: `https://www.hoihcc.org/historical-sources`.
- Library static host: `https://historical-primary-source-library.pages.dev/` via Cloudflare Pages, connected to GitHub. Example source route: `/source/origen-on-prayer-32/`; public source JSON route `/data/sources/origen-on-prayer-32.json`; popup demo `/popup-demo.html`; JS `/assets/source-popup.js`.
- GitHub repository name: `historical-primary-source-library`. The user created GitHub and Cloudflare accounts and authorized GitHub SSO to Cloudflare. A previous chat suggested `github.com/hoihcc/historical-primary-source-library`, but verify the real owner instead of relying on that suggestion.
- Cloudflare Project: `historical-primary-source-library`; deployment type is PAGES, not Worker. Project settings: git connected, production branch `main`, framework `None`, blank build command, output `site`, root repository root.
- Existing published `site/` contains DOCUMENT LIBRARY. `independent-site/` contains optional independent article website but **is deliberately not publicly deployed**.
- Square Story pages contain embedded full-length article HTML snippets; the standard library page embeds an iframe pointing to the Cloudflare library. Original Square heading/nav stay intact. Square Embed Code section LEFT alignment required.
- Current hosting worked under free tier as observed; watch repository size, GitHub Actions minutes, Cloudflare file/build quotas, but **never restrict number of research sources on this basis**. Use separate lawful image archive for large assets if needed.

## B. Timeline of project decisions and work (2026)

1. **Prior publication project:** Created and refined a 23-chapter *Sunday Worship, Part III* article, which established the required affirmative, independent, primary-record-first theological argumentation; original designs use monochrome scholarly typesetting and many archival illustrations.
2. **Halloween, Part I:** Developed and refined a 14-chapter essay plus Introduction and bibliography, incorporating Caesar, Strabo, Diodorus, Pliny, medieval Irish literature, Irish bog bodies, Robert Burns, Hallowtide, archaeological evidence and relevant Scripture. Table-of-contents links were fixed, then minimalist per-chapter 'Return to contents ↑' navigation added. **Keep it intact.**
3. **November 7, morning:** User observed that short citations such as Origen *On Prayer* §32 often omit valuable context; requested a central complete primary-text library and in-page popup readers for every relevant article citation.
4. **Architecture decision:** One portable HTML/JSON/Git repository is master; GitHub version-control → Cloudflare Pages serving library; Square standard `/historical-sources` embeds public library; Square Story articles get in-page source viewer; emergency standalone article website remains independent.
5. **Account setup:** User created GitHub + Cloudflare accounts and connected Cloudflare via GitHub SSO. Initial Cloudflare Worker setup screen corrected to Pages → Connect to Git. The library was successfully deployed to `.pages.dev`, embedded in Square, and visually confirmed in screenshots.
6. **English fidelity problem:** User found a paraphrased Laodicea Canon XXIX where nineteenth-century translation included materially different terms 'judaize' and 'anathema from Christ'. User expressly rejected softened AI working translations; demanded exact published English witnesses, translator/editor/version metadata, preserved epitomes and commentary, and optional—not mandatory—original languages. Publication skill updated accordingly.
7. **Repository updates:** User uploaded revised packages into same GitHub repository; GitHub commits to `main` auto-deployed to Cloudflare. Laodicea XXIX correctly appeared in user screenshot with Ancient Epitome separately attributed. Some multiple 'Original edition' links were duplicated, to be consolidated rather than relabeled arbitrarily.
8. **Expanding scope:** User clarified articles may discover 5, 50, 200 or more new sources. New citations do NOT need preexisting library records; new source registration and verification follow the article, never block its research or publication.
9. **GitHub archive and emergency site:** User requested complete copies of approved final articles in GitHub and portable, standalone complete HTML pages independent of Square. Later restricted active standalone archive to **exactly one current, technically complete, author-approved FINAL per article**; older APPROVED finals zipped for private editorial reference; unfinished or rejected revisions excluded.
10. **Media preservation:** Full-resolution lawful source imagery may be mirrored to local computer and external backup, not necessarily committed to GitHub. Inventory remote images and licenses; preserve documentary images/captions in display.
11. **Automation:** GitHub Actions `archive-pipeline.yml` installed. A user screenshot verified successful run from commit `3162301`, automated output commit `167f31f` pushed to `main`, and matching Cloudflare production deployment at `167f31f` succeeded on November 7, 2026. The standalone popup demo also passed user test.
12. **Broken integration:** After installing Square source-viewer article embeds, user saw MISSING archival photos and numerous source-reading links still going directly to external sites instead of modals. Only ~10 contextual links were newly injected across both articles; legacy citations were not converted. User specifically named Cassius Dio, *Roman History* Book XXXVII URL variants as examples. These defects remain the immediate priority; do not mark resolved without real QA.
13. **Final navigation rule:** Every link in article body and bibliography should be inventoried and classified. Body historical-document citations are **popup FIRST**, with full designated available English text, original external edition, library link, close/Escape and return-to-reading-position. Bibliography entries can remain external and/or link back to article. Internal TOC and decorative image citations must not be hijacked.
14. **Current turn:** User requested update the `theological-blog-publication` skill with all eight audit safeguards and implement them, then additionally requested THIS full-context recovery dossier for catastrophic failure. Current local workspace includes an updated `skill.zip` created during this turn and working repository release under `/mnt/data/work_hoihcc/release`; verify/regenerate their final status before deliverable.

## C. Theological Blog Publication skill — detailed enforceable rules

Skill URI: `skills://theological-blog-publication` (installed globally in this conversation); when **updating a Skill**, read `skills://skill-creator` first and use its packaging/validation process. The entire updated skill must be packaged as `skill.zip`, including `SKILL.md`, `agents/openai.yaml`, assets, references and any scripts. A generated ZIP by itself **does not update the installed Skill**; upload/replace it in the user's Skills interface.

**Style:** Pure `#fff` background, `#000` text, rules, hyperlinks and frames; no accent colors, shaded cards, gradients, arbitrary blue. Old Standard TT for running text/quotations/footnotes/citations; Cormorant Garamond for title, deck, headings, ornamental capitals. Well-spaced nineteenth-/early-twentieth-century theological journal; body approximately 19–20px desktop and 17–19px mobile; line-height approximately 1.6–1.7; maximum reading column around 850px. All section CSS scoped to unique article root. Responsive at 320/360/430/768/1200px, no horizontal clipping.

**Writing method:** Establish identifiable historical setting and named actor → actual archival record/primary artifact → what occurred → its historical significance → justified deduction from specified scriptural/normative premise. Distinct chapter propositions; avoid duplicative primary-artifact boxes and formulaic conclusions. Absolutely no ghost rebuttals, unintroduced objections, authorial meta-commentary ('the historian's task', 'this chapter seeks', 'the article's critique'), gratuitous apologetics for Catholic institutions, or claims based solely on institutional authority, consensus, popularity or marginal status. Contest genuine historical dispute on actual evidence. Distinguish historical event from theological evaluation. Retain substantive evidence and argument; don't truncate scholarship, quotes, figures or links just to simplify.

**Historical source fidelity:** Use an **identified published English translation or English original verbatim**, not AI generated wording; record author, title, dates, English edition, publisher, translator/editor if known, exact passage, source URL, original historical notes and epitomes, public-domain/licensing status. Preserve meaningful terms and punctuation. Ancient-language originals optional auxiliary witness. A popup may display a complete *designated section*, never claim it is the entire book. If exact text/rights unavailable, show transparent source-record popup and external link rather than a fake transcript. Do not conflate ancient canon, Ancient Epitome, Balsamon's much later comment and modern editorial interpretation.

**Citation/visual/preservation QA (eight safeguards):** (1) exhaustive external and internal hyperlink and plaintext URL audit; (2) exact article chapter/passage↔document relation ledger; (3) open cited section first and allow navigation to whole available document; (4) edition and translation preservation; (5) all documentary media protected with rights and local mirror manifest; (6) browser, keyboard, focus, scroll and responsive tests; (7) periodic broken-link monitoring, archival alternatives without silently changing cited edition; (8) only author-approved final-plus-technical article passes publicly prioritized; prior approved finals private ZIP.

**Deliverables:** For each article generate matching `.html` preview and `.txt` Square embed fragment (exact same text), plus standalone HTML, source manifest, media manifest, QA audit and backups. Square fragment begins `<style>` and one article, no `<html>` or `<body>`; standalone is a full doctype HTML page. Preserve TOC and 'Return to contents ↑' links (Halloween 15 links). Readers must not leave article to read a primary citation when a popup can show that exact edition. Preserve external option inside modal. Final bibliography stays conventional.

**QA gate:** No assertion 'fully ready' while images, original prose, link classification, source modal behavior or fidelity are unverified. Report pending exceptions honestly. A new source may be cited even when library ingestion waits; never invent a translation. Root file `references/primary-source-link-and-archive-workflow.md` in updated skill contains acceptance criteria. Separate `references/primary-source-english-fidelity.md` documents source verification.

## D. Articles, canonical approved editions, links and anchors

### 1. *Sunday Worship, Part III* (23 chapters)

- Author-approved stylistic/content final before popup work: `Sunday_Worship_Part_III_Affirmative_Editorial_Revision.html`, companion `_Square_Embed.txt`.
- Later **technical-only** source viewer edition: `Sunday_Worship_Part_III_With_Historical_Source_Viewer.html`, companion `_Square_Embed.txt`; this should be the only ACTIVE article in the independent site **after it has been repaired and verified**. Current technical edition added only ~6 contextual links and is deficient relative to new full-link contract.
- Substantive approach: carefully documented Roman and ecclesiastical Saturday/Sunday worship developments under the author's Hebraic seventh-day commandment standard; primary records Constantine 321, Laodicea Canon XXIX, Gregorian letters, Origen's eastward prayer discussion, Cassius Dio and other witnesses, with peer-reviewed contextual scholarship. Do not recast as vindication of Sunday worship.
- Specific known unconverted body reference: Cassius Dio, *Roman History* Book XXXVII, §§18–19, Earnest Cary historical English Loeb translation, book webpage at `https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cassius_Dio/37%2A.html` (also `/37*.html` and lowercase variants). The exact passage must be read within a popup, with full available document navigation and an original-source link. The host says its transcription of the book is not yet fully proofread; verify edition and avoid falsely claiming textual certification.
- Known broken image: Sippar tablet (remote Wikimedia source); Vatican obelisk image thumbnail URL host incorrect; inspect *every* image, not just these. Do not remove captions or replace documentary plates with irrelevant stock photos.
- Preserve publisher's original bibliographic URLs at final source list. Historical text link in prose: popup, not direct external navigation.

### 2. *Halloween, Part I: A Covenant with Death* (Introduction + Chapters I–XIV + bibliography)

- Content final before navigation improvements: `Halloween_Part_I_Evidence_First_Overhaul_2026.html` and Square TXT.
- Navigation-complete approved final: `Halloween_Part_I_Navigation_Complete_2026.html`, companion Square TXT. TOC links target IDs `part1-section-1` through `part1-section-16`, intro=1, chapters I–XIV=2–15, bibliography=16. Table of contents id `halloween-part1-contents`. Fifteen minimalist 'Return to contents ↑' controls, one after intro and each chapter, implemented with Square-safe inline `scrollIntoView` fallback. TOC and returns tested locally across widths 320/360/430/768/1200 and simulated embedded frame.
- Latest technical-only source-viewer edition: `Halloween_Part_I_With_Historical_Source_Viewer.html`, companion TXT. This edition only added ~4 context links, so it requires exhaustive body citation routing and media audit before it can be deemed technically complete.
- Historical evidence includes Caesar, Strabo, Diodorus, Pliny, medieval Irish tales including Crom Cruach/Adventure of Nera/Lebor Gabála Érenn, archaeology and bog bodies, Robert Burns's *Halloween* (1785), Christian Hallowtide, relevant scriptural considerations. Separate documented ancient testimony from modern inference; no invented causal chain.
- Preserve every original quotation, six or more documentary figures where present, captions, source links, 16 TOC anchors and 15 return links. Do not modify theology or facts merely to fix navigation/source viewer.

**Archival status:** Exactly TWO current final-facing documents should appear on independent emergency site, one per article. Older previously approved final editorial versions may live inside ZIPs under `articles/private-review/<slug>/`. Earlier **rejected/unapproved** drafts should not be archived as articles; they may still have source URL-only leads in research ledgers.

## E. Historical Sources & Texts schema and current corpus

- Canonical curated records in `sources/<source-id>/metadata.json`; generated JSON served at `site/data/sources/<source-id>.json` and human-readable pages at `site/source/<source-id>/index.html`.
- `sources` identifiers in observed local release:
  - `laodicea-canon-29`: *Council of Laodicea*, Canon XXIX, **verbatim published English wording** as nineteenth-century *Nicene and Post-Nicene Fathers* Series II, Vol XIV; 'judaize', 'anathema from Christ'; Ancient Epitome separate; Balsamon commentary separately attributed, not fused into canon.
  - `laodicea-canon-16`: historical English canon; some notes not deposited.
  - `origen-on-prayer-32`: Origen, *On Prayer*, §32, William A. Curtis English translation; full designated §32 as earlier local build reported, verify against linked edition on any modifications.
  - `caesar-gallic-war-6-16`: Caesar, *Gallic War*, VI.16, McDevitte–Bohn (1869) English translation.
  - `gregory-mellitus-601`: Gregory I's letter to Mellitus, *Register* XI.76, Barmby 1898 English edition.
  - `gregory-sabbath-letter-13-1`: Gregory I, *Register* XIII.1 Sabbath letter, Barmby 1898 English edition; corrected specific URL.
  - `tertullian-ad-nationes-1-13`: Tertullian historical English translation linked; candidate unless compared and cleared.
  - `strabo-geography-4-4-4-5`: Strabo, *Geography* IV.4.4–5, source linked; candidate unless compared.
  - `diodorus-library-5-31-32`: Diodorus, *Library* V.31–32; linked historical/modern English text with licensing concern; do not publish full translation without rights decision.
  - `pliny-natural-history-30`: Pliny, *Natural History* Book XXX, Bostock–Riley 19th century English witness linked; candidate unless compared.
  - `vitruvius-architecture-4-5-1`: Vitruvius, *Architecture* IV.5.1, historical English link; candidate unless compared.
- A previous build reported 11 curated records and six 'complete designated English passages'; these are RELEASE METADATA LABELS backed by previous editorial verification, not proof the GitHub workflow independently compared originals. Five others were marked linked/candidate. The file inventory includes ~154 distinct discovered reference URLs from current approved final articles and an earlier URL-only research lead inventory of ~144 references; numbers depend on build. Do not confuse all URLs with distinct primary documents. One link scan counted ~330 HTML hyperlinks across both technical articles (includes navigation, images, scholarship, bibliography, and repeats), only ~10 of which had explicit popup controls—core defect.
- `source-popup.js` uses `data-hsl-source="source-id"`, loads public JSON by CORS, displays text with DOM `textContent` (not untrusted HTML), supports native dialog Escape, close/focus restoration, source page and external original edition links. Standalone demonstration at `/popup-demo.html` was approved; Square Story integration must be checked independently.
- Source status distinctions required: `linked English edition`, `retrieved candidate awaiting comparison`, `verified designated English passage`, `rights unresolved`. Full original works should be cataloged by edition, not combined or AI retranslated.
- IMPORTANT: `data-hsl-source` must not imply approved complete transcription unless the underlying source has that status. Source-record fallback with original-edition link is truthful for unresolved sources.

## F. Current repository directory map and automation

```text
historical-primary-source-library/
  .github/workflows/archive-pipeline.yml
  README.md
  ARTICLE_ARCHIVING.md
  GITHUB_UPLOAD_INSTRUCTIONS.md
  PROJECT_RECOVERY_AND_RESUMPTION.md  <-- THIS RECOVERY FILE
  requirements.txt
  config/new-article-publication.json
  articles/
    records/halloween-part-i/
      publication.json, manifest.json, revisions/<ONE CURRENT FINAL>.html,
      square-embeds/<ONE CURRENT FINAL>_Square_Embed.txt, standalone.html
    records/sunday-worship-part-iii/ (same structure)
    private-review/<slug>/approved-prior-editions.zip
    inbox/<new-article-slug>/publication.json + approved .html + optional square .txt
  sources/<source-id>/metadata.json
  data/article-manifest.json, article-references.json, archived-articles.json,
       discovered-sources.json, media-dependencies.json, archive-source-references.json
  research/ENGLISH_EDITION_AUDIT.md, reference-audit.csv,
           source-leads-from-earlier-research.json,
           english-witness-candidates/ (if eligible and present)
  scripts/build_all.py, build_library.py, archive_articles.py,
          discover_article_sources.py, capture_english_witnesses.py,
          verify_english_editions.py, validate_archive.py,
          prune_legacy_drafts.py, export_backup.py
  tests/test_archive_integrity.py, test_english_witness_capture.py, ...
  site/                       <-- CURRENT CLOUDFLARE OUTPUT ONLY
    index.html, source/<id>/, data/catalog.json, assets/source-popup.js
  independent-site/           <-- EMERGENCY SITE, NOT DEPLOYED ON CLOUDFLARE
    index.html, articles/<slug>/index.html, library/, assets/, data/
  article-integrations/       <-- Square-ready technical .html and .txt editions
```

**Current workflow steps:** `archive-pipeline.yml` runs on push to relevant `articles/**`, `sources/**`, `article-integrations/**`, `scripts/**`, and `.github/workflows/archive-pipeline.yml`, on PRs, manual dispatch and Sunday schedule (`23 11 * * 0` UTC). It checks out GitHub, sets Python 3.13, installs `beautifulsoup4`, prunes pre-final legacy imports, executes `build_all.py`, `validate_archive.py`, runs `unittest` tests, retrieves linked English witness candidates into non-public review area, commits resulting generated files and pushes to main. Cloudflare Pages automatically deploys the committed `site/` directory. Watch for CI feedback loops and correct permissions; the previous automation pushed successfully once.

**Local build / audit commands:**
```sh
python3 -m pip install -r requirements.txt
python3 scripts/build_all.py
python3 scripts/validate_archive.py
python3 scripts/verify_english_editions.py
python3 -m unittest discover -s tests -v
python3 scripts/export_backup.py --output ../HOIHCC-Research-Backup.zip
python3 -m http.server 8000 --directory site
# in another terminal/browser: http://localhost:8000/popup-demo.html
```
To test portable emergency website, use `python3 -m http.server 8001 --directory independent-site` and view `http://localhost:8001/`. `file://` may break fetch-based search and viewers; the standalone archived article pages themselves should still render, but external fonts/media require network.

**New approved article intake:** Add `articles/inbox/<slug>/publication.json` with `archive_policy:"approved_finals_only"`, `current_revision`, `approved_editions:[{"filename":"...Final.html","classification":"final_pass","approved":true}]` and approved HTML; optional same-stem `_Square_Embed.txt`. Only explicitly approved files are imported. Technical successors must have `classification:"technical_improvement"`, `approved:true`, `based_on:<final filename>` and must match pinned editorial prose fingerprint. Automated build preserves only current active HTML and compresses earlier approved finals into `articles/private-review` ZIP. No pre-final manuscripts in active archive.

**Automation limits (accurately distinguish):** GitHub Actions can trigger rebuilds and source URL ingestion after approved files are committed. Square does **not** automatically send the complete authored Story HTML into GitHub via this setup; the final HTML must be registered in repository intake. The witness-capture step retrieves eligible candidates but does not independently certify exact English text or reproduction rights. A passing workflow does not assert all external URLs still work, all images load, all popups operate in Square, or that candidate texts are verified. A link audit, figure audit and E2E browser tests must be added/enforced as release gates where not already implemented.

## G. Popup/link contract and classification

1. Scan **every** `<a href>` and plaintext URL in approved article body, illustrations, footnotes, contents, afterword, and bibliography, without truncation. Record URL exactly as authored, normalized/decoded URL, visible label, DOM location, chapter/section ID, relevant article ID, original edition, and retrieval timestamp.
2. Classify `primary_text`, `primary_document_image`, `historical_artifact`, `secondary_scholarship`, `modern_institution`, `image_provenance`, `internal`, or `other`. Also mark placement `body`, `bibliography`, `toc`, `caption`, or `navigation` and source edition/revision.
3. Normalize Case, `%2A` vs `*`, trailing slash, fragment, query/redirect and known aliases carefully; do not merge two different historical English editions simply because their author and work match. Keep original literal URL and authoritative edition URL intact.
4. In BODY, primary historical document links should **open popup on click** with exact cited section (where possible) and surrounding/full available edition. Preserve original `href` as functional fallback when JavaScript not available. Popup must contain a visibly labeled 'Original source' or 'Published English edition' external link and optional `View in Historical Library` link, plus accessible close, Escape, focus restoration and correct scroll.
5. In BIBLIOGRAPHY/source list, ordinary links to external source sites are fine and may be supplemented by 'Return to cited discussion' anchors. Preserve the bibliography wording and its links, do not hijack it.
6. For unverified English text or rights-pending editions, use a clearly labeled bibliographic popup with metadata and external direct edition link; NO false 'complete' document label. Never block article citations waiting for library ingestion.
7. Internal TOC, return-to-contents, print controls, authorial navigation, image provenance, bibliography links, modern scholarship, DOI links and unrelated site navigation must not be indiscriminately taken over by the source-text popup. Modern scholarship can have a separate preview if justified, clearly labeled as secondary.
8. Build article↔source cross-reference metadata with exact chapter anchor and occurrence; use it for independent search and navigation between source and article.
9. Regenerate source reader markup with safe text insertion; do not `innerHTML` raw third-party text, no arbitrary third-party iframe. Keep modal source links safe (`https:`) and avoid XSS vulnerabilities.
10. Tests must count eligible body links and assert they are popup enabled; bibliography exclusions must be explicit. Source JSON must load from Cloudflare with CORS. Original article prose digest must match approved base with only source-viewer controls excluded.
11. IMPORTANT `Cassius Dio` URL alias record: `https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Cassius_Dio/37%2A.html` and `https://penelope.uchicago.edu/Thayer/e/roman/texts/cassius_dio/37*.html` are linked renditions of Book XXXVII. Its online host says it is a public-domain English Loeb 1914 translation by Earnest Cary, but has NOT yet fully proofread the web transcription. The library record and popup must reflect that.

## H. Image preservation contract

- Every approved figure must retain its source, caption, truthful provenance and aspect ratio. Do not delete images to pass QA or replace genuine artifacts with generic stock.
- Existing article HTML may embed some images as `data:image/...` base64, but many still depend on external hotlinks. Broken remote image URL is a blocker for claiming the article is fully technically complete, but not a reason to discard figure/caption.
- Media manifest `data/media-dependencies.json` should list image URL, article, chapter/figure, retrieval status, host, rights, local original path if mirrored, sha256, caption/provenance relationship and on-page render test result. The initial script currently inventories URLs but DOES NOT guarantee actual successful image load on Square.
- Priority known image defects: Sippar tablet and Vatican obelisk; audit all illustrations on both articles.
- Where lawful, copy high-resolution files into a separately managed LOCAL image backup; consider smaller optimized web copies (but never cropped manuscripts/folios) for durable article display. If image rights disallow redistribution, link to archive/museum instead and track dependency.
- Browser visual QA at 320/360/430/768/1200 width; check document modal does not obscure navigation, internal article TOC still scrolls, source links do not alter copied paragraph text, no mobile clipping.

## I. Research conduct and long-term expansion

- Continue evidence-first independent research: identify relevant sources proactively, not merely the existing 11 archive records. Users specifically value full context because Origen §32 and other excerpts contained further significant evidence beyond quotations. The library should help discover, not narrow, scholarly evidence.
- For all future publications, automatically produce a machine-readable article source manifest at article approval time. Include every source used, paragraph/chapter placement, exact cited edition, external URL, popup availability and internal archive id. Article publication must be possible before all new sources are ingested.
- Repository model is portable HTML and JSON; no paid database necessary. Host can be replaced by any static platform. GitHub repo is primary Git versioned backup, NOT sole safe backup.
- Offline full recovery: current approved authoring HTML, matching Square embed TXT, standalone HTML, library metadata, complete legally publishable English source texts, source URLs, local media manifest, archive scripts, Git workflows, `skill.zip`, an independent ZIP, and ideally a Git bundle in local storage.
- Archive editions are still subject to copyright and accurate historical attribution. Reproduce English full text only when its PARTICULAR translation has public-domain or other lawful republication rights. Reproduce modern scholarship only in permissible excerpt/citation format.

## J. Known issues, implementation boundaries, and 'do not claim' checklist

- **UNRESOLVED at this snapshot:** Complete conversion of in-body historical-source links to popups in BOTH Square article embeds; latest user screenshot demonstrated external-only source links. All hyperlink classification/QA automation not yet proven deployed.
- **UNRESOLVED:** Documented broken archival images in *Sunday Worship* after last Square source-viewer update. Entire illustration audit and lawful robust media fix needed; don't assume fixed from earlier HTML file because screen shows otherwise.
- **UNRESOLVED:** Full verification and transcription of every source linked by all articles. Initial release has 11 curated records, not complete original material for all ~154 distinct citation URLs. English witness intake is candidate capture, not human-certified transcription.
- **UNRESOLVED:** Cassius Dio Book XXXVII verified contextual reader with full relevant passage. Work is linked externally, but library record and in-article modal conversion are pending.
- **UNRESOLVED:** Need an actual Square published Story page test after repaired embeds installed (no invented success claims).
- **UNRESOLVED:** Ensure archived media files and independent website genuinely work if `hoihcc.org` or external image host fails. Document future local-mirror workflow and copyright clearance.
- **UNRESOLVED:** User's last request was to update skill with all eight safeguards AND implement repository release; skill upgrade generated locally but full live routing implementation/deployment must be verified. This dossier must be delivered with skill/repository release.
- **VERIFIED by screenshots:** GitHub Actions archive workflow job success; automatic commit `167f31f` pushed to main; Cloudflare Pages deployment of `167f31f` success; Square standard library page displays; Laodicea XXIX corrected historical English wording visible; standalone popup demo worked to user's satisfaction.
- **DO NOT CLAIM:** Actual GitHub owner verified; legal permission for all images/translations; actual Square Story popups repaired; a file absent from `site/` is automatically private; all URLs point to primary texts; scheduled monitoring is already live unless workflow shows schedule; source fidelity automatically independently proved by checksum alone; perfect offline self-containment while fonts/assets are externally loaded.

## K. Recovery and deployment playbooks

**If Square goes down or the site is suspended:** Retrieve full approved article HTML from GitHub private repository `articles/records/<slug>/standalone.html` or offline ZIP; deploy independent-site folder on another static host, preferably separate provider; preserve old URLs via redirects when possible; verify all images and source library links independent of Square. The emergency website is not publicly accessible until deployed; only current latest approved finals should be in its article index.

**If GitHub fails:** Use local complete repository backup ZIP plus Git bundle (when available). Recover `sources/`, `articles/records/`, `site/`, `independent-site/`, scripts and metadata. Create a fresh repository on another provider if necessary; reconnect Pages or alternate host. A ZIP without `.git` does NOT recover commit history, so maintain a real Git bundle separately.

**If Cloudflare fails:** The `site/` directory is static. Deploy it to any compatible static host; update universal popup base URL and Square library iframe, run browser tests, then verify existing article `data-hsl-source` controls route correctly. Store the new host URL in config rather than hardcoding across every article.

**If this ChatGPT thread/skill installation fails:** Paste Master Prompt + dossier into new conversation; attach `skill.zip`, complete repository ZIP, latest finals; read `skills://skill-creator` before updating skill or repackage it; verify file paths. Ask assistant to inspect all files and continue from known broken link/media integration work without repeating settled questions.

**If image hosts fail:** Inventory original rights and provenance, recover permitted originals from independent local image backup or source institutions, optimize only display rendition while keeping source plate uncropped; maintain caption; add hash. Replace broken URL in the TECHNICAL successor only; never delete source evidence.

**If transcription/edition dispute arises:** Stop labelling the deposited excerpt as verified; recover exact historical English print edition, compare line-by-line with verified edition and separate commentary notes; record rights and edition; preserve all source links and article citation regardless of archival text approval. Example Laodicea XXIX: 'judaize', 'anathema from Christ' are essential. Never soften terminology to make a point.

**If user requests future article:** No source-count ceiling. Finish author's research and article under style/argument rules, audit every link/media, generate article HTML+TXT+standalone+manifest, mark approved final, source viewer for all eligible in-body historical links, publish via Square editor, register approved HTML in GitHub `articles/inbox`, run archive workflow, test Cloudflare and Square live, export offline backup. Do not archive drafts or add them to independent index.

**If new GitHub workflow appears green:** Inspect logs and generated commit, compare to source inventory and run independent browser checks; green CI alone does not establish that historical full texts are truly verified or images loaded.

## L. Compact next-work checklist

- [ ] Validate which current `skill.zip` includes citation-routing rules and THIS disaster-recovery guide.
- [ ] Verify latest approved final HTML comparison and all figures/links before modifying.
- [ ] Classify **every** body link versus final bibliography link; normalize Cassius aliases.
- [ ] Implement body primary-source popup for all eligible occurrences, with truthful metadata fallback.
- [ ] Preserve direct external originals inside popups and ordinary bibliography links.
- [ ] Repair lost images; keep all original archival captions and provenance.
- [ ] Integrate source scanner/link-count gate and media QA into GitHub Actions.
- [ ] Include source map, media manifest, integrity hashes, edition/rights review states.
- [ ] Test standalone and Square embed at mobile+desktop sizes and keyboard/focus.
- [ ] Generate exactly two current active standalone article pages; zip approved prior finals privately.
- [ ] Keep recovery document PRIVATE, distribute separately, bundle in root of repository backup but not public `site/`.
- [ ] Package/validate complete updated skill as `skill.zip`, prepare GitHub upload and offline ZIP.
- [ ] Commit via user account, verify GitHub workflow new commit, confirm Cloudflare production status and Square site after user publishes corrected fragments.

---

**End of catastrophic-recovery dossier.** The practical order of priority remains: **preserve approved prose and figures → repair images and every in-body primary-source popup → enforce automated QA → verify deployment → maintain portable, backed-up final-only archive.**

---

## M. Update after the initial snapshot: automatic source routing release candidate (7 November 2026)

**This section supersedes the earlier snapshot's implementation counts only; it does NOT mean the package has been deployed or proven inside Square.** The existing GitHub Actions/Cloudflare commit `167f31f` remains the last user-screenshot-verified production deployment in this conversation.

- Newly written `scripts/route_article_source_links.py` audits all article anchors by placement and document type, normalizes exact source URLs, and automatically adds source-viewer identifiers to every classified in-body historical-text hyperlink, without altering the displayed anchor label or URL. Bibliography, navigation, modern scholarship and provenance references are inventoried but not hijacked. For future approved articles missing the viewer script, the build adds the reusable popup loader.
- Present release candidate: 330 hyperlink occurrences, 81 routed body citations (24 Halloween, 57 Sunday), no unmatched links currently classified as primary text, 154 distinct external URLs. Other modern institutional/secondary/caption links are recorded and intentionally excluded. Classification is heuristic and should be editorially reviewed where ambiguous.
- Cassius Dio *Roman History* Book XXXVII URL encoding/case aliases now resolve to a distinct `cassius-dio-roman-history-37` record (Earnest Cary, Loeb III, 1914). Its complete passage text is NOT yet independently deposited; popup shows explicit pending bibliographic record and link to the external full Book XXXVII witness. Never claim full Cassius transcription exists.
- Metadata for 61 source records; six complete designated English text records, 55 pending/link-only records. Pending records are not independently verified editions; do not imply that 61 complete original historical texts are hosted.
- `scripts/prepare_image_fallbacks.py` corrects a clearly malformed Wikimedia thumbnail host and registers alternative Commons file routes without removing any historical figures. `scripts/audit_media_dependencies.py` reports all 13 images; two data-embedded, eleven remote and not independently verified as loading. This is not yet a satisfactory final picture fix and must remain an explicit QA blocker.
- Weekly scheduled link-monitoring script `scripts/monitor_source_links.py` performs non-destructive checks of source links from the existing GitHub scheduled workflow, subject to network/robots constraints; never silently removes references. `scripts/capture_english_witnesses.py` caps candidate fetch attempts at eight per run to conserve GitHub Free Actions minutes while retaining all sources in the catalog. The cap limits *network batch size*, never research/document count.
- The workflow file `.github/workflows/archive-pipeline.yml` needs its staging list updated to include `sources` and `article-integrations` so generated new canonical source records are retained in Git. The release supplies replacement YAML for direct GitHub editing because `.github` is a hidden folder that the browser uploader previously rejected.
- `build_all.py`, archive integrity, edition status, and **18+ Python tests** passed in container. A separate ten-viewport browser harness with mocked archive JSON confirmed modal open/close and no horizontal overflow, but **the local network and actual Square Story rendering were not accessible**. Its scroll data at certain narrow widths reflects test click positioning and warrants live checking. The previously approved demo is distinct from the repaired article embedding.
- The updated full-context recovery prompt is packaged in root `PROJECT_RECOVERY_AND_RESUMPTION.md`, separately downloadable `.md`/`.txt`, and in the theological skill reference `references/hoihcc-project-recovery.md`. None of these files should be copied into the public `site/` or `independent-site/` outputs.

**Next immediate priority:** user uploads revised workflow YAML and GitHub update release, confirms new CI-generated commit and Cloudflare deployment; THEN tests candidate Story embeds in Square. Resolve any still missing archival photographs before replacing live articles. Continue ingesting exact published English texts without retranslation and without limiting sources.
