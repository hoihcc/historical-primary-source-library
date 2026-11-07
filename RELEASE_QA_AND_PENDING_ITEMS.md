# HOIHCC Source-Link Automation — Release QA and Remaining Live Checks

**Release prepared 7 November 2026. Status: GitHub-ready candidate, not installed on the live Square Story pages.**

## Automatically checked

- Approved-current editions: exactly **Halloween, Part I** and **Sunday Worship, Part III**, one active HTML file per article. Earlier approved finals remain in private editorial ZIPs; pre-final manuscripts excluded from independent site's public navigation.
- **330** hyperlink occurrences inventoried across both final article HTML files, including body, bibliography, navigation, source/figure provenance and internal URLs.
- **81** body-text historical-document hyperlinks now carry source-popup identifiers; **all existing labels and URLs remain intact**. Of these, 24 are in *Halloween* and 57 in *Sunday Worship*. Final bibliography/source-list links remain external.
- Book XXXVII of Cassius Dio now has a named, edition-specific bibliography record connecting `%2A` and literal `*` URL aliases. The reader is a **linked record awaiting exact text transcription**, not an invented full text.
- **61** source records: six English complete-designated-passage records with edition metadata; **55** linked, metadata-only pending records. This is a link-indexing expansion, not a claim of 61 verified complete historical texts.
- **154** distinct external reference URLs discovered. New research has no source-count ceiling.
- **13** article images and captions preserved: **2** embedded data images, **11** external dependencies. One invalid Wikimedia thumbnail domain normalized; alternate Wikimedia Commons image endpoints supplied to browser as fallbacks.
- `build_all.py`, source fidelity audit, archive digest, and **19 Python regression tests** passed. Ten local sandbox-browser configurations opened and closed modal source readers with mocked source JSON (320, 360, 430, 768, 1200px across both articles), with no horizontal document overflow.
- Source records and independent emergency site are built from portable HTML/JSON; the emergency site remains OUTSIDE deployed Cloudflare `site/` and is unpublished.
- Recovery dossier is stored at repo root, in `skill.zip` reference files, and as separate `.md` and `.txt` downloads; it contains no account credentials.

## What these checks DO NOT establish

1. **Photo recovery in the live Square Story pages:** Network requests to image providers were inaccessible from the local test environment. Commons fallback addresses were prepared, but none of the eleven remote images was certified as loading in the actual Square embed. The Sippar tablet and Vatican obelisk images are priority tests; legally permitted mirroring to local/static assets is the durable solution. Do not say the photo problem is fixed until real browser evidence confirms it.
2. **Complete texts for all newly linked sources:** The 55 pending entries open a truthful documentary record and their external edition URL in the popup. Full texts require exact identified English historical editions, correct passage boundaries, and rights confirmation. A pending record is not a complete source.
3. **Live Square script permissions:** The standalone modal demo was approved, but the corrected, fully routed body links have not been published and tested in Square Story sections.
4. **All hyperlinks are historical documents:** Navigation, modern peer-reviewed scholarship, artifact-provenance pages, modern institutional explanations, and final bibliography links are inventoried but intentionally do not all open ancient-text modals.
5. **No vendor dependency for every remote media file:** Article HTML is portable; uncopied remote images and Google Fonts require outside hosts until mirrored and packaged lawfully.
6. **GitHub Actions installation:** The new workflow YAML must be updated in GitHub so canonical generated `sources/` and generated article integration files are automatically committed. Existing GitHub-to-Cloudflare deployment was verified for the prior commit `167f31f`; **this update is not deployed yet**.

## Next exact actions

1. Install the updated `skill.zip` as replacement for the existing skill, and keep `PROJECT_RECOVERY_AND_RESUMPTION.md` locally.
2. Update `.github/workflows/archive-pipeline.yml` from provided replacement YAML, which stages `sources` and `article-integrations` in addition to the earlier archive outputs.
3. Upload GitHub update package into the **existing** `historical-primary-source-library` repository. Do not create a new repository or Cloudflare Pages project. Keep hidden `.github` out of browser upload; edit YAML directly on GitHub.
4. Confirm GitHub Actions is green and automatically pushes generated source + site updates; confirm Cloudflare production deployment matches the new generated commit.
5. Test both corrected Story embeds in Square preview and on a published staging article, checking Cassius Dio body popup, English text display, bibliography direct links and ALL archival images. Fix remaining remote-image failures before replacing final reader-facing Story embeds.
6. Export a fresh Git ZIP + optional Git bundle and separately mirror legally reusable full-resolution documentary images to local backup.
