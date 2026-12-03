# Public Notion preservation audit

> **Media correction after source-completeness checks:** decoding the public image-proxy GIFs did not prove complete animation preservation. All 27 proxy GIFs were truncated to 60 frames. The complete signed source uploads have now been independently retrieved and backed up; their playback derivatives preserve **all 12,734 source frames**, variable presentation timestamps, and last-frame hold duration. See `gif-video-optimization.json` and `video-optimization.md`. Earlier proxy image/frame counts below describe the initial restoration stage, not complete original-animation coverage. The current machine-readable audit uses these verified derivatives and updated file hashes. Current site gate: **327 pages, 18,904 local references, zero errors**.


## Result and scope

The crawl enumerated **132 source pages**: the public root, **21 wiki/technical pages**, and **110 scene-gallery database rows**. Both database queries returned `hasMore: false`; the scene collection query was checked independently of its saved view's `page_sort`. Page content pagination was exhausted, including three chunks for Import Custom Assets and two for UnrealCV+. Collapsed toggle descendants required additional explicit `loadPageChunk` requests: an empty cursor alone did **not** mean every descendant had been returned. The final traversal has **zero missing reachable block IDs and zero failed fetches**.

This is coverage of the currently public reachable snapshot, not a claim about deleted, private, previously published, or unlinked pages. Public source wording can itself be stale or erroneous.

## Measured content preservation

`notion-coverage.json` maps every measured unit to source page UUID/title, block UUID/type/property, matching current Markdown files, archive path, and independently checked archive coverage.

| Unit type | Source units | Exact match in non-archive docs at audit time | Preserved and checked in archive |
| --- | ---: | ---: | ---: |
| Text properties / table cells | 5,185 | 3,604 | 5,185 |
| Code properties | 50 | 23 | 50 |
| Hyperlinks / bookmark URLs | 188 | 167 | 188 |
| **Text + code + link total** | **5,423** | **3,794 (69.96%)** | **5,423 (100% of measured units)** |

A unit is a nonempty public block property, excluding file size, code language, and wiki ownership metadata; a rich-text hyperlink is an additional unit. Counts are occurrences by page/block/property, not counts of unique sentences. Exact text/code matching normalizes Markdown markup, punctuation, case and line breaks. Hyperlinks are checked literally or via the explicit original-Notion-to-local-page rewrite. Reworded explanations can be marked unmatched even when semantically equivalent. The comparison is a current non-archive-doc scan, **not an immutable pre-migration baseline**; SHA-256 fingerprints record the exact inputs used. All 50 code properties were preserved verbatim as historical material, not tested as current API instructions.

**The 100% above is deliberately limited to measured text/code/link units. It is not 100% binary media, visual layout, translation, executable correctness, or historical-site coverage.** Images containing text are preserved as images, not transcribed/OCR-audited.

## Media actually restored

- 262 source image/video block occurrences are inventoried.
- All **171 image occurrences** now have **171 source-block-specific image/GIF files**, independently retrieved using each original source URL and block UUID through the public Notion image proxy (not guessed from basenames). These total **267,204,348 bytes**, and all 171 passed Pillow's image-container verification.
- **19 video occurrences** have local files: ten source-block-specific video downloads (**464,679,523 bytes**) plus existing local assets/transcodes for other occurrences. FlexibleRoom's previously missing `environment_aug.mp4` is now downloaded and linked locally. All ten newly downloaded videos completed full ffmpeg raw-video stream decoding with exit status zero and no stderr; a separate null-muxer run exhibited duplicate-timestamp warnings from original timing.
- **72 external video occurrences** retain their actual original external source hyperlinks (YouTube/Vimeo/etc.); these are not downloaded or claimed as locally mirrored video binaries.
- The root upload `MyVideo_2.mp4` has also been restored by its source block UUID (`1b12621c-4d8a-80be-8af0-e71582701756`): **322,045,229 bytes**, H.264/AAC, **173.347 seconds**, 1920×1080. Full video-stream decoding returned zero errors. Thus **190/262 media occurrences have local files**, the remaining **72 are preserved external video links**, and **no source-uploaded media block is unmirrored**. This does not claim external-video offline availability or byte identity with Notion originals.
- Image restoration is bounded (16 MiB per image, 200 MiB per invocation). The optional automatic small-video restoration fetches uploads whose source-declared size is at most 32 MiB; the one large root video was restored separately with a 512 MiB safety cap. Previously downloaded files are reused. Ambiguous filenames such as `image.png` are not guessed across source files; UUID-specific proxy downloads resolve them.
- Local file SHA-256 values and sizes are in the machine-readable inventory. `binary_verified: false` is intentional: file integrity/association and image decoding do not establish byte equality with Notion's original upload (the public image proxy can transform it).

## Restored material and current execution guidance

The archive includes full text, code, ordered table cells, bookmark descriptions/URLs, nested toggle content, image captions, source download hyperlinks, benchmark tables, PAK commands and known-issue callouts. In particular the source Import Custom Assets page contains substantial PAK mounting/inspection/registration reference material absent or intentionally replaced in the current guide; it is preserved without presenting it as supported current commands.

Every source page carries a historical-warning banner linking to the maintained Getting Started and UnrealCV guide. Every archive Markdown file has `search.exclude: true`; the built search index contains **zero** `/notion/` records. The archive index remains browsable. Chinese documentation explicitly links to the English originals rather than claiming an invented translation.

Original root-relative `/UUID?pvs=25` Notion links are rewritten to archived local pages where available, otherwise to absolute public Notion URLs. Source URLs and IDs remain in the audit JSON. Markdown and raw HTML media paths are treated differently to match MkDocs output-directory behavior.

## Original platform download hyperlinks

These were recovered from the original Getting Started rich-text annotations, not inferred from general download collections. Their current download availability/platform compatibility has **not** been validated:

- Linux: `https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/files/UE4_ExampleScene_Linux_0527_25.zip`
- Windows: `https://app.filen.io/#/f/fe1ccbff-85c7-4b8c-a155-41b51ac75d16%23LpR6CZdX7Sxqk0HjhrgMQL7qltYdRKOM`
- macOS: `https://app.filen.io/#/f/3be33a7d-297b-4faf-87e7-450cb0f833f9%23IECcaSYlzkBzh4GIP5yy0eJbqqZ7fpPF`

The source says UE4 exemplar: six maps, under 3 GB; UE5 exemplar: four maps, about 10 GB, global illumination and ray tracing enabled by default. Its full-version heading says more than 60 GB storage, but provides no additional download hyperlink in the fetched reachable content. A hidden code annotation points to an old anonymous repository; it is preserved only in the historical archive, not recommended for installation.

## Reproduce

From the repository root:

```sh
.venv/bin/python tools/notion_audit.py --snapshot /path/outside/repository/notion-snapshot
# Optional bounded restoration of missing image bodies:
.venv/bin/python tools/notion_audit.py --snapshot /path/outside/repository/notion-snapshot --restore-images
# Optional bounded uploaded videos (external embeds and large uploads excluded):
.venv/bin/python tools/notion_audit.py --snapshot /path/outside/repository/notion-snapshot --restore-small-videos
# Rebuild and audit without network:
.venv/bin/python tools/notion_audit.py --snapshot /path/outside/repository/notion-snapshot --offline
.venv/bin/python -m unittest discover -s tools -p 'notion*_test.py'
.venv/bin/python -m mkdocs build
.venv/bin/python tools/check_site.py
```

Actual raw snapshots are outside the repository at `/home/zfw/.hermes/cache/scratch/unrealzoo-notion/full` (630 JSON responses, fingerprints in the report). They may contain expiring URLs and unrelated record-map metadata and must **not** be committed. No credentials were used; no signed URLs are written into archive pages or the committed audit.

Verified execution: **9 unit tests pass**, all 171 images/GIFs fully decode (**1,764 frames**), all ten restored videos fully decode without errors, MkDocs build succeeds, and the site gate checks **327 built pages / 18,738 references with zero errors**. Those site totals include concurrent work by other agents and can grow as maintained docs change.

## Remaining limitations

- External video destinations may change independently and are not offline mirrors. No currently reachable uploaded image/video block remains without a local file.
- Chinese source-page translations are not completed; the explicit English source fallback is used.
- Snapshot values and historical commands are not certified for the latest gym/UnrealCV APIs. Follow current maintained guides for execution.
- Covers the public reachable snapshot only; deleted/private/unlinked legacy material cannot be proven absent or recovered without another source.
