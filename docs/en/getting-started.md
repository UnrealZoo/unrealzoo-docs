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

| Package | Where to download | When to use it |
| --- | --- | --- |
| **Current UE5.7 full package** (~70 GB) | [ModelScope](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/files) · [Hugging Face](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5) | Current features with the v3.1 code branch |
| Previous UE5.6 package | [ModelScope](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/tree/master/UnrealZoo_UE5_6_v3.0.0) | Established v3.0 workflows |
| Legacy UE4/UE5 demos | [UE4 collection](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/files) · [UE5 collection](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/files) | Older Notion examples; select a matching package |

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
