# Bilingual feature-guide verification

## Scope

- All 33 maintained top-level English pages have independent Chinese sources; no maintained page relies on English fallback.
- Added practical, source-grounded bilingual MuJoCo, Runtime MCP, and Perception & Customization guides, linked from navigation, both homepages, Getting Started and What's New.
- Completed both custom-asset guides through packaging, copying, startup, capability discovery, mounting/scanning/loading and optional spawning. Both render 18 headings and 12 images.
- Restored Chinese explanatory text, comments and small control labels, aligned What's New references/version matrix, and fixed malformed code fences.
- Localized Chinese gallery filters, tags, details, notes and the native fallback table without changing scene identifiers, canonical filter values, links or code identifiers. Searches accept original English values and Chinese labels.
- Added standard Apache-2.0 license text and consistent EN/ZH licensing boundaries. Third-party engine/content, models, policies and dependencies retain their own licenses.
- Historical Notion originals remain archives, not newly translated current guidance.

## Verification

- `python -m unittest discover -s tests`: 28 tests pass.
- `python -m unittest discover -s tools -p 'notion*_test.py'`: 12 tests pass.
- Full media/build/resource/site gate and separate strict MkDocs build pass.
- Site scan: 333 HTML pages, 20,615 local references, zero errors. Resource scan: 1,131 references, zero missing resources.
- All 78 Python fences in maintained EN/ZH sources parse.
- Existing general documentation/asset-import checker: 72 Python blocks, 86 API signature bindings, zero errors. Its legacy CLI checker assumes `-e/--env_id`; new specialized guides were excluded from that CLI pass and audited separately, rather than misreporting the generic checker as covering all new command forms.
- MuJoCo evidence records 12 actual isolated upstream parser checks; Perception & Customization records eight documented invocations across seven scripts. Parent reran the latter against the pinned source, including seven API bindings and actual recording/occupancy command builders. See `feature-source-audit-*.json` for sources, SHAs, contracts and caveats.
- Parent parsed MCP JSON/TOML examples and checked Bash syntax in both languages. The dedicated MCP audit additionally checks archived tool-schema fields and source links. Live `tools/list` remains authoritative, not the archived schema count.
- Real-browser Chinese gallery: 110 scenes; both `室外` and `Exterior` return 76 results; FlexibleRoom details show Chinese taxonomy and notes. Canonical option value remains `Exterior` while its label is `室外`.
- Real-browser Chinese asset guide: all 12 images load with nonzero natural width, complete later packaging/validation headings render, no malformed fence swallowing.
- Independent factual and code/security reviews completed. Corrected the one required factual issue: Parkour hold-to-move and R reset are Windows-only; POSIX commands persist until changed or stopped with Space. Hardened gallery option creation to use DOM textContent rather than HTML strings.

## Validation boundaries

No Unreal Engine build, cooking, actual PAK mount/spawn, MuJoCo inference, GPU sensor output or live MCP listener/tool execution was performed. Parser/API/schema/build/browser checks do not establish those runtime behaviors. Binary/package capabilities, exact engine/platform compatibility and external policy licensing must still be verified for the user's actual installation.
