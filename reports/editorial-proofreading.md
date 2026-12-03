# Editorial proofreading verification

Baseline: `1ecdccfbb7e584171a8dc332d27c625dd0a95403`; scope: 66 maintained EN/ZH Markdown sources, excluding the historical Notion archives.

## Applied checklist

- Corrected the seven Markdown occurrences of `Imcompatable`, plus `icluding`, `rendering ,`, `examplar`, `sequneces`, the two `a item` sentences (including `picks/drops` agreement), and `BluePrint`.
- Standardized all 18 prose/table occurrences of `Navmesh` to `NavMesh`. Lowercase paths, package names and command identifiers were not normalized.
- Changed exactly 642 Chinese taxonomy-cell commas across 109 gallery rows to full-width Chinese punctuation, confined to columns 2–7 and protecting inline code/links. All 110 scene rows remain present.
- Added spaces in `每批显示 24 个场景`.
- Removed 22 excessive blank-line runs: three-or-more blank lines in prose and two-or-more at EOF. Ordinary two-blank-line separation and fenced-code layout remain intact.
- Removed trailing whitespace from 54 lines. Three actual Markdown hard breaks use explicit `<br>` instead, preserving their rendering. Double spaces on list-item endings did not produce hard breaks and were removed without introducing new breaks.
- Additionally corrected the English interactive gallery display through a `valueLabels` compatibility alias. Existing dataset fields/category keys and all scene identifiers remain unchanged; the corrected label is searchable.

## Safety checks

- Python ASTs are identical before/after for every maintained Python fence.
- Both gallery sources retain identical code literals and Markdown link destinations.
- All 66 rendered articles retain exactly the same link destinations, image URLs, element IDs and line-break counts.
- Original English dataset fields are identical; only the display-alias metadata is added.
- 33 regression tests plus 12 Notion tests pass; 722 local media files pass the media gate.
- Strict MkDocs build passes; 333 pages / 21,040 local references have zero errors.
- Real browser: English corrected-label search returns the original five matching scenes; Chinese native table renders full-width punctuation while preserving the `Abandoned District` identifier, with no viewport overflow.

Counts above are per-category checks, not an additive total of changed lines or overlapping scan findings. This is an editorial change, not a new API/runtime audit.
