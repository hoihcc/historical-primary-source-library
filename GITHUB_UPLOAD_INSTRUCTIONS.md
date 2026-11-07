# HOIHCC Historical Sources — GitHub Update Instructions

## What this update does

It preserves exactly two current final-facing article editions, contains the historical document library, and installs the GitHub Actions automation. Older approved final passes are ZIP-compressed under `articles/private-review/`, not listed in the independent public site. The independent emergency website is kept under `independent-site/` and is not part of the Cloudflare Pages output directory, `site/`.

**Important privacy note:** The private-review ZIPs are private only while this GitHub repository is private. Please verify **Settings → General → Danger Zone / Change repository visibility** indicates a PRIVATE repository before uploading them. Do not publish the ZIPs through Cloudflare or make this repository public without reviewing their contents.

## One-time automation setup

1. Open the existing `historical-primary-source-library` repository on GitHub.
2. Go to **Settings → Actions → General**. Under **Workflow permissions**, select **Read and write permissions** and save. If organization settings prevent changing this, GitHub Actions can validate but cannot commit generated changes.
3. Keep the existing Cloudflare Pages project and Git connection. Its build command stays **blank** and its build output directory stays `site`. Do **not** create a new Worker or Pages project.
4. In the repository's **Actions** tab, ensure workflows are enabled for the repository.

## Upload using GitHub's website (recommended for the prepared small bundle)

1. Download **HOIHCC_GitHub_Browser_Upload.zip**, and extract it on your Mac.
2. In Finder, press **Command + Shift + .** to reveal hidden files such as `.github` and `.gitignore`.
3. Open the existing GitHub repository's `main` branch. Select **Add file → Upload files**.
4. Drag **all contents of the extracted bundle**, not the containing folder. The small upload package is deliberately below GitHub's 100-file browser-upload limit. It contains `articles/`, `sources/`, `scripts/`, `.github/`, and other source/config files but omits generated `site/` and `independent-site/` files. Existing deployed files are NOT to be deleted manually.
5. Enter commit message: **Automate approved-final archive and source library**. Commit directly to `main`.
6. Open **Actions → Validate and preserve research archive**. Confirm the workflow succeeds. It automatically generates and commits `site/`, `independent-site/`, and updated indexes. This second commit is the generated deployment commit.
7. Open **Cloudflare → Workers & Pages → historical-primary-source-library → Deployments**. Confirm the newest production deployment succeeds. Then inspect `https://www.hoihcc.org/historical-sources`.

If the Actions workflow reports a permission error, recheck Step 2. If a validation fails, leave the existing live Square pages unchanged and inspect the error. The independent emergency site is *not* being separately published by this upload.

## After the library update

Current Square Online articles still retain their existing content until their Embed Code sections are deliberately replaced with the prepared `article-integrations/*_Square_Embed.txt` files. Test the popup on one published article first, then apply it to the other. No original article text is changed in these integration copies.

## Adding future articles

- Finish and approve each article independently, using any number of new historical sources. Save the final complete HTML and exact Square fragment.
- Add it to `articles/inbox/<article-slug>/` together with an explicit `publication.json` approval manifest (see `ARTICLE_ARCHIVING.md`).
- Commit. GitHub Actions inventories all linked URLs, stores the current final article and source references, updates the searchable library and standalone site, and triggers Cloudflare deployment. Unverified linked sources remain usable immediately without being mistranslated or falsely shown as complete library transcriptions.
- Square's Story editor must still be used to publish the article unless a verified compatible publication integration is added. GitHub Actions does not read unpublished Square article HTML automatically.

## Offline preservation

Download **HOIHCC_Research_Independent_Backup.zip** and store a copy locally and in a second independent location. The backup includes the private-review ZIPs. The article archive and library can be republished independently from the `independent-site/` folder with any static host. External images remain external unless legally mirrored onto local storage.

### English edition intake automation

The next successful GitHub Actions run will stage candidate English-edition
captures from currently pending curated source records. Check
`research/english-witness-candidates/` after the run. The capture stage is
non-public and does not modify published complete-text records. Publication
requires edition and rights review; no source is limited in its use in new
articles during this process.
