# Getting Started

Get a Python-controlled UnrealZoo environment running, then choose a task-specific guide.

!!! tip "Choose a matching code branch and binary"
    For a new installation, follow the current **v3.1 code + UE5.7 full package** workflow below. The older UE4/UE5 examples are preserved in [Legacy Notion examples](#legacy-notion-examples). Do not mix their launch commands or map names with a newer package. See [Version compatibility](version-compatibility.md).

## 1. Install the Python interface

You need Git, Python 3.9+, and a binary built for your operating system. The current upstream quick start recommends Conda; feature demos are primarily verified on Windows. A platform badge does not mean every package is available on that platform.

```bash
git clone --branch v3.1 https://github.com/UnrealZoo/unrealzoo-gym.git
cd unrealzoo-gym
conda create -n unrealzoo python=3.9 -y
conda activate unrealzoo
python -m pip install --upgrade pip
python -m pip install -e .
```

The current `v3.1` project pins **OpenAI Gym 0.10.9** and **UnrealCV 1.3.2**; it uses Gym's four-return `step()` API, not Gymnasium's API. The editable install includes that client. Do not independently upgrade it without checking compatibility. Check that both packages import in the same environment:

```bash
python -c "import gym_unrealcv, unrealcv; print('gym_unrealcv OK; unrealcv', unrealcv.__version__)"
```

## 2. Download and locate a binary

Choose the **UE5.7 full package for your operating system** (about 70 GB) and use the `v3.1` code branch. Check the platform and patch version in the table before downloading.

| Operating system | ModelScope · ZIP download | Hugging Face · file page |
| --- | --- | --- |
| **Linux** | [UE5.7 · Linux · v3.1.5](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/resolve/master/UnrealZoo_UE5_7_v3.1.5/UnrealZoo_UE5_7_Linux_v3.1.5.zip) | [UE5.7 · Linux · v3.1.3](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5/blob/main/UnrealZoo_UE5_7_Linux_v3.1.3.zip) |
| **Windows (Win64)** | [UE5.7 · Win64 · v3.1.5](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/resolve/master/UnrealZoo_UE5_7_v3.1.5/UnrealZoo_UE5_7_Win64_v3.1.5.zip) | [UE5.7 · Win64 · v3.1.3](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5/blob/main/UnrealZoo_UE5_7_Win64_v3.1.3.zip) |
| **macOS** | [UE5.7 · Mac · v3.1.1](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/resolve/master/UnrealZoo_UE5_7_v3.1.1/UnrealZoo_UE5_7_Mac_v3.1.1.zip) | No UE5.7 macOS package currently published; use ModelScope. |

!!! note "Check the package version, not just the download channel"
    The two channels currently carry different patch releases, as labeled above. Do not assume their packages are identical. The macOS UE5.7 package is available on ModelScope but is not yet listed in the [Hugging Face UE5 repository](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5/tree/main). A UE4 Mac demo is **not** a substitute for the current UE5.7 workflow.

??? note "Previous releases and legacy demo downloads"
    For established `v3.0` workflows, use the [previous UE5.6 package](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/tree/master/UnrealZoo_UE5_6_v3.0.0). The following **UE4 example packages are for older Notion tutorials only**, not the current `v3.1`/UE5.7 instructions:

    | Operating system | ModelScope · ZIP download | Hugging Face · file page |
    | --- | --- | --- |
    | Linux | [UE4 · Linux · 0527_25](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/resolve/master/UE4_ExampleScene_Linux_0527_25.zip) | [UE4 · Linux · 0527_25](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE4/blob/main/UE4_ExampleScene_Linux_0527_25.zip) |
    | Windows | [UE4 · Win · 0422_25](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/resolve/master/UE4_ExampleScene_Win_0422_25.zip) | [UE4 · Win · 0422_25](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE4/blob/main/UE4_ExampleScene_Win_0422_25.zip) |
    | macOS | [UE4 · Mac](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/resolve/master/UE4_ExampleScene_Mac.zip) | [UE4 · Mac](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE4/blob/main/UE4_ExampleScene_Mac.zip) |

    For other historical builds, browse the [UE4 collection](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/files) or [UE5 collection](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/files) and match the binary to its tutorial.

Allow additional disk space for extraction. Download a package that explicitly supports your operating system, extract it, and set `UnrealEnv` to the directory containing the package.

=== "Linux / macOS"

    ```bash
    export UnrealEnv=/path/to/UnrealEnv
    ```

=== "Windows CMD"

    ```cmd
    set "UnrealEnv=D:\path\to\UnrealEnv"
    ```

=== "Windows PowerShell"

    ```powershell
    $env:UnrealEnv = "D:\path\to\UnrealEnv"
    ```

Check the path in the **same terminal** where you will launch the example:

```bash
python -c "import os; p=os.environ.get('UnrealEnv'); assert p and os.path.isdir(p), f'Invalid UnrealEnv: {p}'; print('UnrealEnv:', p)"
```

## 3. Run a first environment

From the `unrealzoo-gym` repository root, run the current keyboard navigation example:

```bash
python example/navigation/keyboard/navigation_keyboard_human.py -e UnrealNavigation-SuburbNeighborhood_Day-MixedColor-v0
```

**Expected result:** the configured binary starts and a navigation environment opens. These instructions follow the [upstream quick start](https://github.com/UnrealZoo/unrealzoo-gym/tree/v3.1#-quick-start); a graphics-capable machine and the downloaded binary are required to run the simulator.

!!! note "Automatic launch versus manual connection"
    Standard Gym demos launch the configured binary automatically. Go1 examples and several recording/runtime tools instead connect to a binary or Editor session that you start manually. If the mouse cursor disappears, press the backtick key (above Tab) to release it.

## 4. Choose the next step

- **Understand observations and actions:** [Gym interface](gym-interface.md) and [UnrealCV+](unrealcv.md).
- **Select a world:** [Scene gallery](scene-gallery.md), [environment list](environment-list.md), and [environment naming](environment-naming-convention.md).
- **Control entities:** [Playable entities](playable-entities.md), [navigation](navigation-system.md), and [weather](weather-system.md).
- **Build an experiment:** [Active visual tracking](active-visual-tracking.md), [VLM agents](vlm-agent.md), and [human demonstrations](human-demonstration.md).

## New-feature workflows

- [MuJoCo robots](mujoco.md): physics ownership, robot policies, locomotion, and visual Parkour.
- [Runtime MCP](runtime-mcp.md): connect an agent to the packaged runtime, discover tools, and control the scene safely.
- [Perception & customization](perception-and-customization.md): LiDAR, occupancy, camera transport, drones, and external 3DGS/PAK assets.

## Troubleshooting the first run

| Symptom | Check |
| --- | --- |
| `ModuleNotFoundError` | Activate the installation environment; use `python -m pip` with that interpreter. |
| Example script is not found | Run from the repository root and check that the script exists on your selected branch. The legacy scripts below belong to older workflows. |
| Invalid `UnrealEnv` or binary not found | Run the path check above; confirm the extracted package is under that directory and matches the platform. |
| Unknown environment or unavailable feature | Match the code branch, binary version, task registration, and map name; see [version compatibility](version-compatibility.md). |
| Connection fails | Check the binary is running as required by the example and that another session is not using the same port. See the [user guide](user-guide.md). |

## Legacy Notion examples

The UE4/UE5 demo map lists, screenshots, folder layout and historical commands remain available in the [original Getting Started archive](notion/91c9ba4a-8b78-4db5-8f6f-c9920d1bc779.md). They describe older releases and are **not the current recommended execution path**. Use the installation and smoke-test workflow above for the current code branch.
