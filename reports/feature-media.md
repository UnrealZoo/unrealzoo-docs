# Original feature-demonstration media

The maintained EN/ZH MuJoCo, Runtime MCP and Perception & Customization guides now embed the original upstream demonstrations rather than only describing them.

- **49 source assets:** 17 inline original GIFs, 31 original PNGs and one original MP4 link.
- **MuJoCo:** Go1 keyboard control; combined, third-person and depth Parkour views; Micro Duck locomotion.
- **Runtime MCP:** complex-scene navigation, multi-direction scene captioning, character appearance changes and scene generation. Four collapsible screenshot galleries include all 30 source PNGs, including the pre-generation view.
- **Perception/customization:** LiDAR animation and dashboard screenshot, synchronized occupancy/depth, both camera-focus animations, drone appearance and 3D navigation, social animation, and external 3DGS loading.

## Delivery and provenance

`feature-media.json` records the exact repository commit, source path, URL, byte count, SHA-256, dimensions and frame count for every asset. Local static images are identical to upstream bytes and shared by both languages: 19,082,267 bytes in total. GIFs and the MP4 use immutable upstream URLs to preserve their complete original data without exceeding the existing GitHub Pages site budget. This retains a GitHub raw-media availability dependency; images are not silently represented by a single GIF frame or a truncated proxy.

`tools/sync_feature_media.py --gym GYM_CHECKOUT --mcp MCP_CHECKOUT` regenerates the bilingual embeds and PNG copies. It checks every source Git blob against the pinned commit before copying or linking it. Running it twice leaves generated files unchanged.

## Verification

- Fully decoded 4,050 frames across the 17 original GIFs and decoded all 31 PNGs.
- All 49 immutable original URLs return HTTP 200; supplied content lengths match source bytes.
- 29 regression tests and 12 Notion tests pass.
- Full media gate: 722 local files, zero failures. Shared `docs/assets` is now included in this gate.
- Strict MkDocs build passes; 333 pages and 21,040 references have zero errors.
- Real browser: MuJoCo Parkour GIF renders; all 34 MCP GIF/PNG figures load; four screenshot galleries expand; no horizontal overflow in the tested viewport.
- Chinese captions and alternative text accompany the same media as the English pages. Original screenshot UI text is not edited or misrepresented as translated software UI.

These media are upstream demonstrations, not new simulator, policy or live MCP executions performed during this documentation update.
