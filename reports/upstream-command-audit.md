# Upstream execution and command audit

Audit date: 2026-12-02 (Asia/Shanghai). Documentation changes only; no commit or push.

## Sources and scope

Independent shallow clones were created in scratch; existing user clones were not changed.

| Source | Branch / version | Exact source revision |
|---|---|---|
| [UnrealZoo-Gym](https://github.com/UnrealZoo/unrealzoo-gym/tree/v3.1) | default `v3.1` | `01f56d4180c8dba2f5ca65430a61cb59e76b2ba0` |
| [UnrealCV](https://github.com/unrealcv/unrealcv/tree/5.2) | default `5.2`; Python client `1.3.2` | `67d466a246c7bacffab5392312b0746191fa5c10` |
| [Served latest command contract](https://docs.unrealcv.org/en/latest/reference/commands.html) | Read the Docs `latest` | Retrieved separately; do not equate its build with the default Git branch |
| [Served development inventory](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/commands.html) | UnrealCV Dev for UnrealZoo | Development availability label, not a second open-source plugin distribution |

Technical top-level pages in both locales were checked. `index.md`, `getting-started.md`, and `scene-gallery.md` remained under the parent task's ownership. No `tools/notion*` or Notion archive files were changed by this audit. Original Blueprint tables, historical examples and media were retained, with applicability warnings rather than deleted coverage.

Authoritative feature pages checked: [overview](https://docs.unrealcv.org/en/latest/unrealcv_plus/overview.html), [PAK](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html), [panorama](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/panoramic-camera.html), [recording](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/video-recording-pipeline.html), [spawning](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/object-spawning-from-path.html), and [annotation](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/annotation-system.html).

## Inventory checked

### Gym packaging, registration and executable examples

- `pyproject.toml`: Python `>=3.9`, **`gym==0.10.9`**, **`unrealcv==1.3.2`**. Despite packaging description wording, this is the legacy Gym API, not Gymnasium's five-return API.
- `gym_unrealcv/__init__.py`: task, map, action and observation registration; task maps register reset variants `v0` through `v6`. A registered combination does not prove its observation/augmentation implementation works.
- `gym_unrealcv/envs/base_env.py`, `navigation.py`, `agent/character.py`: per-agent action-space lists, reset/step/render behavior, category selection, spawning, navigation target API, Blueprint command strings and animation mapping.
- `gym_unrealcv/envs/wrappers/{configUE,augmentation,early_done,time_dilation}.py`: exact constructor parameters and task assumptions. Population upper bound is exclusive when bounds differ; early-done needs `info['metrics']['target_viewed']`.
- All eight distinct current script paths present in the audited technical pages exist, and their genuine `argparse.add_argument` nodes were executed in isolation. Both `-e` and `--env_id` are registered. Help was generated without importing the demos or starting keyboard listeners:
  1. `example/multi_agent/HeterogeneousCooperation/Aerial-Ground-Cooperative.py`
  2. `example/multi_agent/baseline/multi_keyboard_plus_random.py`
  3. `example/multi_agent/baseline/multi_random_baseline.py`
  4. `example/navigation/keyboard/navigation_keyboard_drone.py`
  5. `example/navigation/keyboard/navigation_keyboard_human.py`
  6. `example/tracking/basic/tracking_auto_basic.py`
  7. `example/tracking/basic/tracking_keyboard_animal.py`
  8. `example/tracking/navmesh/tracking_auto_navmesh.py`

### UnrealCV API and command registration

- `client/python/unrealcv/api.py`: `UnrealCv_API(port, ip, resolution, mode='tcp')`, `get_image(cam_id, viewmode, mode='bmp', ...)`, bound spawning/location methods, and `spawn_object_from_path` fallback.
- `client/python/unrealcv/plus_api.py`: **`UnrealCvPlusAPI(UnrealCv_API)`** owns PAK, panorama, recording, annotation, CID discovery and development convenience methods. `Client` is the socket layer; the base API does not own those extended methods in this source revision.
- `client/python/unrealcv/__init__.py`: exported class names and client version `1.3.2`.
- `client/python/unrealcv/launcher.py`: exact `RunUnreal` and `start` parameters; keyword launch example; `nullrhi` explicitly disables image rendering.
- Regenerated C++ command schema with upstream `tools/command_schema/generate_schema.py`: **133 commands**. Exact template sets and all row metadata except line numbers match the committed schema. Fifty rows have stale source line numbers; no command-template differences were found.
- Confirmed registered core templates include `vget /unrealcv/commands`, numeric-camera lit/depth capture, class-based spawning, object location, and level switching.
- The **21 exact required development templates per locale** in `unrealcv.md` all appear in the separately retrieved latest development inventory. These are build-time/reference checks only. The examples now fail closed against the connected server's `vget /unrealcv/commands`; availability is never inferred from Python method existence.

## Corrections made

Both English and Chinese technical pages were corrected together:

- Fixed invalid indentation and positional-after-keyword syntax in the launcher/connection examples; replaced undefined CLI argument dependencies with explicit launch settings and clearly marked executable placeholders.
- Corrected image capture to use `viewmode='lit'`, not `mode='lit'`.
- Switched extended examples to the source-correct `UnrealCvPlusAPI`, pinned the documented client to the Gym dependency, and explained standalone-client versus server/plugin installation.
- Added an exact-template capability guard and per-workflow requirements for PAK, panorama, recording, path spawning (including no-annotation), and annotation. Removed an unconditional warmup setter absent from the served command inventory; build-specific controls remain described as optional/historical.
- Added deep authoritative links, server-side path semantics, build/version caveats, and warnings about legacy upstream `Client` convenience examples.
- Corrected per-agent Gym random-action sampling and retained the four-return legacy Gym contract. Added launch/population wrappers before reset, missing imports, and preservation of returned wrappers.
- Corrected wrapper population bounds (5/10 means 5–9), `tcp`/`unix` versus nonexistent documented WebSocket mode, early-done task requirements, and `nullrhi` versus offscreen-rendering semantics.
- Corrected reset-augmentation guidance for both `track_train` and `FlexibleRoom`, and distinguished environment registration from actual modality support.
- Replaced fictitious `pygame`/dict keyboard remapping with the current `pynput`/`key_state` and mixed-action animation-index pattern. Corrected J/L description to turning rather than strafing. Kept direct game-binary demonstration controls distinct from Python-demo controls.
- Removed duplicated explicit `self` arguments from bound spawning/location calls, quoted literal class/actor names, labeled raw `vbp` examples as console text, corrected current `set_open_door` and `nav_to_target` example names, and removed inline console comments from command arguments.
- Marked legacy entity tables/class names, weather examples, dedicated demonstration binaries, PAK packaging paths, and v3.0 JSONs as package-dependent/historical. Current Blueprint mappings link to source; unknown binary behavior is not claimed verified.
- Corrected changelog's wrapper/reset ordering and made development-feature release notes explicitly non-contractual.

## Actual validation results

Reproducible dependency-free check added:

```bash
python tools/check_upstream_examples.py \
  --gym /home/zfw/.hermes/cache/scratch/audit-unrealzoo-gym \
  --unrealcv /home/zfw/.hermes/cache/scratch/audit-unrealcv
```

Result in `reports/upstream-command-audit-results.json`:

- **64** Python fenced blocks parsed.
- **66** documented API call signatures bound against upstream AST signatures.
- **8** isolated real script parsers built, `-e` parsed and help generated.
- **4** genuine upstream command-builder methods exercised in `return_cmd=True` mode: PAK mounting, panorama, recording and annotation. Returned strings were checked; no fake simulator responses were used.
- **0** checker errors.

Additional commands actually run:

- `python tools/command_schema/generate_schema.py --help` succeeded.
- Schema generation to scratch succeeded: `Wrote 133 commands`.
- `.venv/bin/python -m mkdocs build --site-dir /home/zfw/.hermes/cache/scratch/upstream-audit-site` succeeded (both locales). Nonfatal output includes Material end-of-life notice and Notion archive pages intentionally outside direct nav.
- Initial `.venv/bin/python tools/check_site.py --site /home/zfw/.hermes/cache/scratch/upstream-audit-site --report /home/zfw/.hermes/cache/scratch/upstream-audit-site-check.json`: **327 pages, 18,809 references checked, zero errors**.
- Final fresh rebuild succeeded, but the subsequent site check saw **18,811 references and 9 missing media references in Chinese Notion archive pages** (concurrent archive work outside this audit's scope): `500525d1-2657-4174-bbe7-1fe8ded49fac`, `6e42ff72-5573-45ee-a1e1-15e2398a609a`, and `beecf355-e71a-49c6-a846-7d5e6decef6a`. Exact missing paths are in the scratch site-check JSON. These files were not edited here; parent task must resolve them before claiming a clean final whole-site gate.
- `git diff --check` succeeded after whitespace corrections.

## Unresolved upstream differences and runtime limitations

1. **Served docs are not identical to default source.** Latest development inventory contains MVRC, SOMA GLB and MetaHuman commands absent from this default branch's C++ server implementation, even though Python development wrappers may exist. Do not promise these features merely because the latest site or a Python method exists.
2. **Some upstream feature prose still instantiates socket `Client` and calls high-level convenience methods.** That is inconsistent with client 1.3.2 source. Local examples deliberately follow the actual exported API classes, while linking to authoritative command templates.
3. The committed open-source schema has stale line annotations in 50 rows; regenerating preserves the same 133-command contract. Use the actual source revision rather than trusting line numbers in isolation.
4. Generic `vbp` registration cannot validate the function list, case, argument order, asset availability or collision behavior of a packaged Blueprint. Legacy `nav_to_goal` tables remain historical; current `Character_API.nav_to_goal` emits `nav_to_goal_bypath`, `nav_to_obj` emits `nav_to_target`, and `set_cam` emits `x y z roll pitch yaw`. The older class/appearance tables were not promoted to current universal guarantees.
5. Observation IDs such as Gray/CG/Pose are registered more broadly than the inspected observation implementation demonstrates. Color/Mask/Depth are recommended for initial checks; registration-only examples are labeled. No unsupported modality was represented as tested.
6. **No simulator was launched.** No binary download, graphics/GPU test, image capture, PAK mount, asset cook/spawn, Blueprint execution, recording, runtime MCP call or runtime server inventory was performed. Source inspection and command-string tests do not establish any of those outcomes.
7. The tool interpreter lacks `pip`, Gym, UnrealCV, NumPy, OpenCV and Docker; no large ML/graphics dependencies were installed. The repository's existing `.venv` supplied MkDocs. Isolated parser tests intentionally bypass demo imports and display/keyboard side effects; they are not full `python demo.py --help` execution.

## Parent-task handoff: Getting Started

- Current keyboard path `example/navigation/keyboard/navigation_keyboard_human.py` and `-e/--env_id` are valid; no path substitution is needed.
- Explicitly state current `v3.1` requirements: Python >=3.9, Gym 0.10.9, UnrealCV 1.3.2. Do not recommend an unqualified client upgrade after installing the pinned Gym project.
- Keep old `example/random_agent_multi.py`, `example/tracking_demo.py`, and `example/keyboard_agent.py` commands visibly within the legacy section; they are not current root-level script paths.
- A successful import is not a simulator smoke test. A useful current baseline supports `--episodes`, `--num-agents`, `--max-steps`, `--no-display`, and `--save-first-frame`; these flags were found in the real baseline parser, but binary execution still needs a matching package and graphics runtime.
- The capability boundary and runtime limitations above must remain visible in any final user-facing verification summary.
