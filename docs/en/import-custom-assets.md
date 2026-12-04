# Import Custom Assets

Package assets from **your own Unreal Engine project** into a cooked `.pak`, then load them in a compatible UnrealZoo binary. This workflow does not require an editable UnrealZoo `.uproject` download and does not provide UnrealZoo source assets. Only package and distribute content you have permission to use.

> **Match the target build.** The current recommendation is **v3.1 code + a UE5.7 package**; see [Getting Started](getting-started.md) and [Version Compatibility](version-compatibility.md). Cook with the target binary's exact UE version and OS/platform, and compatible plugin dependencies. A Windows PAK is not a Linux/macOS PAK; content cooked for UE5.6 is not assumed compatible with UE5.7. All editor screenshots and UE5.6/v3.0 paths below are **historical examples**, not a current package manifest.

## Quick Start

1. Create your own matching UE project and organize assets under `Content/MyAssets/`.
2. Assign a Primary Asset Label and chunk, configure packaging and Asset Manager, then cook/package for the target platform.
3. Locate the generated custom chunk PAK and copy it into the actual UnrealZoo package's `Content/Paks/` directory without replacing its existing files.
4. Start the binary using its matching launch configuration. Automatic mount/scan is **packaged-build-dependent**.
5. Check mount state, resolved package paths, asset discovery and loading. Test spawning separately only if the server supports it.

## Prerequisites

- A downloaded UnrealZoo binary for your target OS, with external PAK loading support.
- Your own UE project using the same engine version and required compatible plugins/classes. The Python client cannot add missing server plugins or native classes.
- Assets and their dependencies that you are authorized to cook and use.
- Familiarity with UE asset creation, cooking and packaging.
- For the optional API checks: the matching Python environment from [UnrealCV](unrealcv.md) (`unrealcv==1.3.2` for the documented v3.1 gym setup). PAK commands are optional UnrealZoo server extensions, not guaranteed by the public core plugin or the Python package.

## Step 1. Create a PAK File

Follow Unreal Engine's normal cook/package workflow. See the [Epic runtime PAK tutorial](https://dev.epicgames.com/community/learning/tutorials/7Bj8/unreal-engine-example-project-loading-pak-files-at-runtime) and the [current UnrealCV PAK workflow](https://docs.unrealcv.org/en/latest/tutorials/pak-workflow.html). A PAK containing uncooked editor assets is not a substitute for target-platform cooked content.

### 1. Organize Assets

Place the assets to export in a dedicated folder in your own project:

```text
Content/
└── MyAssets/
    ├── Meshes/
    ├── Materials/
    ├── Textures/
    └── Characters/
```

Include required materials, textures, skeletons and other dependencies in the cook. Resolve missing references before packaging. Content that depends on a native class or plugin absent from the target binary cannot be made usable simply by mounting its PAK.

### 2. Create a Primary Asset Label

In the Content Browser:

```text
Right Click
 └── Miscellaneous
      └── Data Asset
           └── PrimaryAssetLabel
```

<figure class="uz-doc-figure"><img src="../assets/a07824904c28.jpg" alt="Historical editor example: create a Data Asset" width="1400" height="1020" loading="lazy" decoding="async"></figure>

<figure class="uz-doc-figure"><img src="../assets/cfb9c323a2fa.jpg" alt="Historical editor example: select PrimaryAssetLabel" width="622" height="470" loading="lazy" decoding="async"></figure>

Create a new label asset:

<figure class="uz-doc-figure"><img src="../assets/35ead8015161.jpg" alt="Historical editor example: new label" width="1600" height="460" loading="lazy" decoding="async"></figure>

Configure it:

| Setting | Value |
| --- | --- |
| Chunk ID | `111` (example only; select an unused ID) |
| Apply Recursively | Enabled |
| Cook Rule | Always Cook |

Use a distinct positive chunk ID for each custom content chunk, avoiding IDs already used by the target package or other custom chunks. Reserve `0` for the base content in this workflow; `111` is not guaranteed to be free in every package.

<figure class="uz-doc-figure"><img src="../assets/49fc7848c6e6.jpg" alt="Historical editor example: label settings" width="1400" height="848" loading="lazy" decoding="async"></figure>

Add the assets to the label's `Explicit Assets` / `Explicit Blueprints` fields (wording may vary by editor version). Put ordinary assets such as meshes and levels in the asset list, and character/actor Blueprints in the Blueprint list. Ensure their required dependencies are cooked too.

<figure class="uz-doc-figure"><img src="../assets/b933e803c772.jpg" alt="Historical editor example: explicit asset lists" width="1018" height="432" loading="lazy" decoding="async"></figure>

### 3. Configure Packaging

Open:

```text
Edit
 └── Project Settings
      └── Packaging
```

<figure class="uz-doc-figure"><img src="../assets/2aae2170c060.jpg" alt="Historical editor example: Packaging settings" width="1400" height="502" loading="lazy" decoding="async"></figure>

For this standalone PAK workflow:

- Enable **Use Pak File**.
- Enable **Generate Chunks**.
- Disable **Use Io Store**.

Do not assume copying a `.pak` from an Io Store build also transfers the content stored in its `.utoc`/`.ucas` containers. This guide uses cooked PAK chunks, not an Io Store import procedure.

### 4. Configure Asset Manager

Open:

```text
Edit
 └── Project Settings
      └── Asset Manager
```

For the `PrimaryAssetLabel` entry, disable **Is Editor Only**, as in the historical workflow. Check that your labels and asset directories are covered by the project's Asset Manager configuration.

<figure class="uz-doc-figure"><img src="../assets/dfef10e57443.jpg" alt="Historical editor example: PrimaryAssetLabel Asset Manager setting" width="1400" height="1470" loading="lazy" decoding="async"></figure>

### 5. Cook and Package the Project

Select the **same target platform as the UnrealZoo binary**. For Windows, the historical menu example is:

```text
Platforms
 └── Windows
      └── Package Project
```

<figure class="uz-doc-figure"><img src="../assets/154619852d6b.jpg" alt="Historical editor example: package for Windows" width="1600" height="882" loading="lazy" decoding="async"></figure>

Choose an output directory:

<figure class="uz-doc-figure"><img src="../assets/c92006ce3433.jpg" alt="Historical editor example: select output directory" width="1399" height="832" loading="lazy" decoding="async"></figure>

Wait for cooking and packaging to finish:

<figure class="uz-doc-figure"><img src="../assets/2eb2729a3658.jpg" alt="Historical editor example: packaging progress" width="344" height="88" loading="lazy" decoding="async"></figure>

Confirm success in the editor notification and packaging log. Resolve missing assets, unsupported classes and cook errors before proceeding.

<figure class="uz-doc-figure"><img src="../assets/fe3b3c781674.jpg" alt="Historical editor example: packaging complete" width="338" height="70" loading="lazy" decoding="async"></figure>

For Linux or macOS, use that platform's packaging workflow and required toolchain instead. Re-cook/re-package for each target engine/platform combination; do not just rename a Windows PAK.

### 6. Locate the Generated PAK

The historical Windows output layout is:

```text
OutputPath/
└── Windows/
    └── YourProject/
        └── Content/
            └── Paks/
                └── pakchunk111-Windows.pak
```

Actual project, platform, chunk and filename suffixes depend on the build. Select the custom chunk corresponding to your label, not the base `pakchunk0` or the whole packaged application. Check that any dependencies assigned to other chunks are available in the target too.

<figure class="uz-doc-figure"><img src="../assets/8418fdd89d5e.jpg" alt="Historical Windows example: generated PAK files" width="626" height="138" loading="lazy" decoding="async"></figure>

## Step 2. Import into UnrealZoo

### 1. Copy the PAK File

Stop the target application before copying. Find the **actual extracted package's** project `Content/Paks/` directory. Copy your compatible custom PAK there, retaining the original package files. Multiple custom chunks can coexist if their filenames, chunk IDs and asset paths do not conflict.

Historical UE5.6/v3.0.1 Windows example only:

```text
UnrealZoo-UE5/
└── UnrealZoo_UE5_6_v3.0.1/
    └── Windows/
        └── UnrealZoo_UE5_6/
            └── Content/
                └── Paks/
                    └── pakchunk111-Windows.pak
```

Do not create this old path inside a UE5.7 package. Use the layout of your downloaded target build. For explicit API mounting, an alternative is a readable location on the **UE server machine**; a Python-client-local path is insufficient when the server is remote.

### 2. Start UnrealZoo

Launch the binary normally using the matching [Getting Started](getting-started.md) configuration. A build that implements startup discovery can search `Content/Paks/`, mount custom PAKs and scan their assets. **This is not guaranteed for every binary.** Check the runtime log and the API inventory rather than assuming that copying the file completed the import.

Mounting only exposes the container. Package-path resolution, Asset Registry scanning, successful asset loading and spawning are separate checks. Materials/textures are not standalone actors; a level needs a supported level-loading workflow rather than an actor spawn call.

## Step 3. Verify Mounting and Asset Availability

### 1. Check Server Capabilities and Mount State

The following example targets the source-checked `UnrealCvPlusAPI` interface, not convenience methods on socket `Client`. See [UnrealCV](unrealcv.md) for installation and server/client distinctions. Replace the address, port and PAK path; use a server-side path without spaces for this example.

```python
from unrealcv import UnrealCvPlusAPI

api = UnrealCvPlusAPI(port=9000, ip='127.0.0.1', resolution=(640, 480))

def require_commands(required):
    response = api.client.request('vget /unrealcv/commands')
    if not isinstance(response, str) or response.lower().startswith('error'):
        raise RuntimeError('Cannot inspect server command templates; check its build/help')
    missing = set(required) - set(response.splitlines())
    if missing:
        raise RuntimeError(f'Unsupported server command templates: {sorted(missing)}')

require_commands([
    'vset /pak/mount [str] [uint]',
    'vget /pak/ismounted [str]',
    'vget /pak/mounted',
    'vset /pak/scan [str] [uint]',
    'vget /pak/assets [str]',
    'vget /pak/load [str]',
])

pak_path = 'D:/CustomPaks/pakchunk111-Windows.pak'
# Linux example: '/home/user/CustomPaks/pakchunk111-Linux.pak'
if not api.is_pak_mounted(pak_path):
    print(api.mount_pak(pak_path, pak_order=0))
if not api.is_pak_mounted(pak_path):
    raise RuntimeError('PAK is not mounted; inspect the server log')
print(api.get_mounted_paks())
```

If inventory lookup fails or a required template is absent, stop this optional workflow and check that package's documented capabilities. Installing a newer client does not upgrade its server. A successful mount response alone is not an asset-load or spawn test.

### 2. Inspect Paths, Scan and Load

Continue in the same Python session. Replace `/Game/MyAssets` and the object path with the **actual paths resolved by your PAK**. Filesystem paths, Unreal package paths and object paths are different; do not derive a valid `/Game/` mount merely from the source project's folder name.

Current served documentation provides these optional diagnostics; only use them when the connected server exposes the exact templates:

```python
require_commands([
    'vget /pak/registered_paths [str]',
    'vget /pak/registered_status [str]',
])
print(api.client.request(f'vget /pak/registered_paths {pak_path}'))
print(api.client.request(f'vget /pak/registered_status {pak_path}'))
```

`registered_status` reports package-path existence and loadability (`found|missing`, `loadable|not_loadable`). If unavailable on an older build, use its log and supported file/asset inspection commands; do not interpret missing diagnostics as proof of success. Source-supported `get_pak_files()` and `get_pak_assets_in_pak()` additionally require `vget /pak/files [str]` and `vget /pak/assets_in_pak [str]`, respectively.

After confirming the mount/package mapping:

```python
print(api.scan_pak_assets('/Game/MyAssets', force_rescan=True))
print(api.get_pak_assets('/Game/MyAssets/*'))
asset_path = '/Game/MyAssets/Meshes/Chair.Chair'  # replace with a real object path
print(api.load_pak_asset(asset_path))
```

Confirm the expected asset appears and loads without an error; an empty list is not a successful import. Current [PAK reference](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html) defines `/pak/register` as a compatibility scan alias whose category argument is ignored, **not** AssetPool category registration. Do not infer automatic Gym population selection from this command or from mounting alone; older examples/docstrings may describe different behavior.

### 3. Optionally Verify a Spawnable Asset

Only use an asset type supported by the target server's path-spawning implementation (for example a compatible actor Blueprint or static mesh), not an arbitrary texture, material or level. Continue with the verified `asset_path` above, replacing it if necessary:

```python
require_commands([
    'vset /objects/spawn_from_path [str] [str]',
    'vget /objects',
])
spawned_name = api.spawn_object_from_path(asset_path, 'CustomAssetCheck')
if not spawned_name or spawned_name not in api.get_objects():
    raise RuntimeError('Spawn not verified; inspect asset type, dependencies and server log')
print(f'Verified actor: {spawned_name}')
api.client.disconnect()
```

Actor-list verification confirms existence, not correct appearance, collision, animation or task integration. Inspect those separately in the running scene. Do not unmount content while actors or assets still depend on it; stop the application before removing the custom PAK.

## Troubleshooting and Evidence

- **Mount fails:** verify server-side file existence/read permissions, target UE/OS compatibility and the package's external PAK support.
- **Mounted but assets missing:** inspect the PAK's mount mapping, case-sensitive paths, cooked contents, dependencies and scan results.
- **Found but not loadable / cannot spawn:** check exact object paths, supported asset type, engine/plugin/native-class compatibility and cook logs. Rebuild the content for the target rather than assuming cross-version compatibility.
- **Loaded but absent from Gym:** mounting and scanning do not update every map JSON, asset pool or task configuration. Integrate only through interfaces supported by the matching build.

References: [current PAK workflow](https://docs.unrealcv.org/en/latest/tutorials/pak-workflow.html), [current PAK command semantics](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html), [Python PAK methods at audited UnrealCV source](https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/client/python/unrealcv/plus_api.py), [path-spawning implementation](https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/client/python/unrealcv/api.py), and [v3.1 external-content compatibility notes](https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/example/new_features/README.md#6-dynamic-3dgs-environment-load). Latest served diagnostics can differ from the audited Git/client version; the connected server inventory is decisive. Verify mounting, loading, and spawning results in the target runtime.
