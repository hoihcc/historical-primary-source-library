# Article-first publication and automatic preservation

This system has **no limit on the number of sources introduced by an article**. The source library follows the research, not the reverse.

## New article workflow

1. Create and approve the finished article in the established nineteenth-century research style. Use as many new primary documents, historical artifacts, and secondary works as the evidence warrants.
2. Include ordinary exact-edition source hyperlinks and, when a corresponding complete English passage is already verified in the archive, a `data-hsl-source` link for the optional source popup. Citations to new documents **do not wait** for library ingestion.
3. Deposit **only editorially approved final editions** and their complete Square fragments in `articles/inbox/<stable-article-slug>/`. Include `publication.json` with an explicit approval list (example below). Drafts, intermediate editorial attempts, and unapproved versions are not archived. Use a different filename for each final or content-preserving technical improvement.
4. Commit the files. The GitHub workflow inventories all cited URLs, copies **only the current approved final technical edition** under `articles/records/`, ZIPs prior approved editions into `articles/private-review/`, writes each article's standalone `standalone.html`, prepares a complete portable alternative site under `independent-site/`, and commits derived products to GitHub.
5. Cloudflare Pages continues to publish the documentary library under `site/` using the **existing blank build command** and output directory `site`. GitHub Actions commits its generated changes to `main`, triggering another Cloudflare deployment. The intermediate deployment after a manual commit may temporarily show the older catalog until the bot's generated-file commit succeeds. No new Cloudflare project or Python build configuration is required.
6. Publish the article on Square Online independently. Square publishing is a separate editorial UI action; there is no confirmed general API access to create/modify Square Story pages from this repository.
7. If desired, update `articles/records/<slug>/publication.json` with the published Square URL. That cross-reference does not change the article's text.

## Resilience and independence

- `articles/records/<slug>/revisions/` holds **only the current approved final-facing edition** (final pass with all approved technical improvements), with a SHA-256 checksum. Drafts and superseded editions are excluded.
- `articles/records/<slug>/square-embeds/` holds the exact current Square fragment where provided.
- `articles/private-review/<slug>/approved-prior-editions.zip` retains superseded, approved final passes for internal reference, not as public HTML reading pages. **The ZIP is accessible to anyone with GitHub repository access. Keep the repository private** if older editions must remain confidential.
- `articles/records/<slug>/standalone.html` is a complete HTML document usable away from Square.
- `independent-site/` is an independent website with an article catalog, a source library, and a local popup script. Publish it as-is on any static host, preferably via a **different provider** if maximum platform independence is desired.
- Every `<article>` is preserved verbatim in its full narrative text and is checked against its original edition during every automated build.
- Remote illustrations remain dependent on their original media hosts until they are mirrored where licenses permit. The data ledger `data/media-dependencies.json` tracks them. Research text is already preserved, even when a remote image is unavailable.
- `scripts/export_backup.py` produces a self-contained, checksum-recorded ZIP **outside** the repository. Make independent local or Drive copies of this ZIP regularly. To preserve full Git history use `--git-bundle` in a real Git clone.

## Research ingest and fidelity

`data/discovered-sources.json` records all article-linked external URLs without filtering for whether the source already exists in the archive. It never generates translations. Full text is published only from `sources/<source-id>/metadata.json` when an exact licensed or public-domain English edition has been verified. Unverified citations are available in articles immediately, while the documentary library shows their discovery status.

The workflow does not automatically scrape, copyright-clear, or certify arbitrary third-party text, and it cannot guarantee recovery of a newly written Square Story unless its **authoring HTML is also committed to this repository**. For resilient publication, preserving the approved finished manuscript and its publication approval manifest are the required trigger.

## Free-tier economics

- Article HTML is normally small; avoid adding repeated high-resolution media binaries without a preservation plan.
- Cloudflare Free Pages: 20,000 published `site/` files, each up to 25 MiB; 500 builds/month.
- GitHub repositories should remain ideally below ~1 GB; a file larger than 100 MiB cannot be committed normally.
- GitHub Free private Actions: 2,000 minutes/month and 500 MB of artifacts (separate from ordinary repository files). This workflow uploads **no Actions artifacts**.
- Backups are **not committed to GitHub** (they would unnecessarily multiply storage usage). Download a backup to local storage and another independent location.

## Local build

```sh
python3 -m pip install -r requirements.txt
python3 scripts/build_all.py
python3 scripts/export_backup.py --output ../HOIHCC-Research-Backup.zip
```

When building on a laptop, run a local web server for interactive search:

```sh
python3 -m http.server 8000 --directory independent-site
```

## Required archive approval control

For each new article, create `articles/inbox/<slug>/publication.json` containing:

```json
{
  "archive_policy": "approved_finals_only",
  "publication_status": "archive_only",
  "current_revision": "Example_Article_Final.html",
  "approved_editions": [
    {"filename": "Example_Article_Final.html", "classification": "final_pass", "approved": true}
  ]
}
```

Only files explicitly named in `approved_editions` with `approved: true` are imported. After ingestion, only the selected `current_revision` remains an active HTML file; earlier approved finals are ZIP-compressed into the private-review folder. The repository stores a pinned editorial-text fingerprint to ensure source-viewer and navigation updates do not alter substantive text even after the preceding final HTML is archived.
For a navigation, source-popup, or CSS-only successor, include:

```json
{"filename": "Example_Article_Final_With_Viewer.html",
 "classification": "technical_improvement", "approved": true,
 "based_on": "Example_Article_Final.html"}
```

The technical version's complete article text must match the approved base or its pinned editorial fingerprint once the optional `data-hsl-source` controls are removed. A genuine editorial rewrite must pass the publication skill again and enter the archive only as a separately approved `final_pass`, never disguised as a technical correction. The repository cannot itself determine whether arguments satisfy the publication standards; the author must explicitly approve the final pass. Prior approved editions are saved in `articles/private-review/` ZIPs (private only to the extent that GitHub repository access is restricted). Old source-link leads from earlier research are retained as URLs only in `research/source-leads-from-earlier-research.json`, not as abandoned article manuscripts.

## Older GitHub prototype cleanup

Earlier GitHub commits may already contain unapproved HTML under `research/imports/`. The new Actions workflow automatically deletes these working-tree files and commits their removal. This does **not** erase their prior Git history; a separate, explicitly approved history rewrite would be needed for that. The archive **catalog**, **current repository tree**, and **independent-site output** contain only approved finals and technical successors.

## Automated source-edition retrieval and editorial verification

The weekly and source-change GitHub Actions job now runs
`python scripts/capture_english_witnesses.py`. This downloads linked English
witnesses for curated records that are not yet complete and stores proposed
readable text under `research/english-witness-candidates/<source-id>/` **only
where private snapshot storage is permitted**. For sources requiring separate
rights review, it stores bibliographic metadata, a page fingerprint and a
retrieval status instead of copied text.

**This is not automatic scholarly certification.** Source websites can contain
menus, marginalia, multiple translations, later commentary, incomplete scans,
or imperfect OCR. A capture is never inserted into `sources/*/metadata.json`
or into `site/` by this script. A source must first have an edition-specific
transcription compared against the identified printed English translation,
correct passage boundaries, editorial-note separation, and confirmed rights.
Only then can its `review_status` and `full_text_status` be advanced.

The verification script checks that complete records have the expected English
edition metadata and a fixed integrity hash. That hash catches later changes
but **cannot independently establish that the original approved transcription
was correct**. No automation should misrepresent the flag as an external
word-for-word comparison. Future improvements may compare two independent
trusted witnesses, but disputed variants require editorial judgment.

The source scanner does not limit research or publication. New articles may cite
any number of new historical works, whether or not their library transcription
is yet approved. A source remains directly linked from the article during
archival review.
