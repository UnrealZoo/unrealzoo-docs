# 快速开始

先跑通一个可由 Python 控制的 UnrealZoo 环境，再根据研究任务选择后续指南。

!!! tip "代码分支与二进制包必须匹配"
    新用户建议采用下方的 **v3.1 代码 + UE5.7 完整包** 路径。原 Notion 中的 UE4/UE5 示例保留在[旧版 Notion 示例](#legacy-demo-packages)中。不要混用旧示例的脚本、地图名与新版本二进制包；详见[版本兼容](version-compatibility.md)。

## 1. 安装 Python 接口

需要 Git、Python 3.9+ 和适用于本机操作系统的二进制包。上游快速开始推荐使用 Conda；目前新特性示例主要在 Windows 上验证。项目支持多个平台，不代表每个包都提供所有平台的构建。

```bash
git clone --branch v3.1 https://github.com/UnrealZoo/unrealzoo-gym.git
cd unrealzoo-gym
conda create -n unrealzoo python=3.9 -y
conda activate unrealzoo
python -m pip install --upgrade pip
python -m pip install -e .
```

当前 `v3.1` 项目固定依赖 **OpenAI Gym 0.10.9** 和 **UnrealCV 1.3.2**，使用 Gym 的四返回值 `step()` 接口，而非 Gymnasium 接口。可编辑安装会同时安装该客户端；请勿在未核对兼容性时单独升级。在同一环境中验证两个包都可导入：

```bash
python -c "import gym_unrealcv, unrealcv; print('gym_unrealcv OK; unrealcv', unrealcv.__version__)"
```

## 2. 下载并配置二进制包

请按本机操作系统选择 **UE5.7 完整包**（约 70 GB），搭配 `v3.1` 代码分支。下载前请核对下表中的平台与补丁版本。

| 操作系统 | ModelScope · ZIP 下载 | Hugging Face · 文件页面 |
| --- | --- | --- |
| **Linux** | [UE5.7 · Linux · v3.1.5](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/resolve/master/UnrealZoo_UE5_7_v3.1.5/UnrealZoo_UE5_7_Linux_v3.1.5.zip) | [UE5.7 · Linux · v3.1.3](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5/blob/main/UnrealZoo_UE5_7_Linux_v3.1.3.zip) |
| **Windows（Win64）** | [UE5.7 · Win64 · v3.1.5](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/resolve/master/UnrealZoo_UE5_7_v3.1.5/UnrealZoo_UE5_7_Win64_v3.1.5.zip) | [UE5.7 · Win64 · v3.1.3](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5/blob/main/UnrealZoo_UE5_7_Win64_v3.1.3.zip) |
| **macOS** | [UE5.7 · Mac · v3.1.1](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/resolve/master/UnrealZoo_UE5_7_v3.1.1/UnrealZoo_UE5_7_Mac_v3.1.1.zip) | 暂未发布 UE5.7 macOS 包，请使用 ModelScope。 |

!!! note "下载时核对具体版本，不要把两个渠道视为完全同步"
    当前两个渠道的补丁版本不同，已在链接中标明。macOS 的 UE5.7 包已在 ModelScope 上架，但 [Hugging Face UE5 文件列表](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE5/tree/main)中尚无对应包。UE4 Mac 示例包**不能替代**当前 UE5.7 工作流所需的二进制包。

??? note "上一版与旧版示例下载"
    已有 `v3.0` 工作流可继续使用[上一版 UE5.6 包](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/tree/master/UnrealZoo_UE5_6_v3.0.0)。下列 **UE4 示例包仅用于旧版 Notion 教程**，不适用于本页当前 `v3.1` / UE5.7 启动步骤：

    | 操作系统 | ModelScope · ZIP 下载 | Hugging Face · 文件页面 |
    | --- | --- | --- |
    | Linux | [UE4 · Linux · 0527_25](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/resolve/master/UE4_ExampleScene_Linux_0527_25.zip) | [UE4 · Linux · 0527_25](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE4/blob/main/UE4_ExampleScene_Linux_0527_25.zip) |
    | Windows | [UE4 · Win · 0422_25](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/resolve/master/UE4_ExampleScene_Win_0422_25.zip) | [UE4 · Win · 0422_25](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE4/blob/main/UE4_ExampleScene_Win_0422_25.zip) |
    | macOS | [UE4 · Mac](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/resolve/master/UE4_ExampleScene_Mac.zip) | [UE4 · Mac](https://huggingface.co/datasets/UnrealZoo/UnrealZoo_UE4/blob/main/UE4_ExampleScene_Mac.zip) |

    其他历史构建可在 [UE4 资源库](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE4/files)或 [UE5 资源库](https://modelscope.cn/datasets/UnrealZoo/UnrealZoo-UE5/files)中查找，请与对应教程的版本匹配。

请额外预留解压空间，并确认所选包支持本机操作系统。解压后，将 `UnrealEnv` 设置为包含二进制包的目录。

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

在**稍后运行示例的同一个终端**中检查路径：

```bash
python -c "import os; p=os.environ.get('UnrealEnv'); assert p and os.path.isdir(p), f'Invalid UnrealEnv: {p}'; print('UnrealEnv:', p)"
```

## 3. 启动第一个环境

在 `unrealzoo-gym` 仓库根目录执行当前版本的键盘导航示例：

```bash
python example/navigation/keyboard/navigation_keyboard_human.py -e UnrealNavigation-SuburbNeighborhood_Day-MixedColor-v0
```

**预期结果：**脚本启动已配置的二进制包，并打开导航环境。步骤依据[上游快速开始](https://github.com/UnrealZoo/unrealzoo-gym/tree/v3.1#-quick-start)整理；运行模拟器需要具备图形能力的机器和已下载的二进制包。

!!! note "区分自动启动与手动连接"
    标准 Gym 示例会自动启动配置好的二进制包；Go1 及部分录制、运行时工具则要求先手动启动二进制包或 Editor，再由脚本连接。若鼠标光标被游戏捕获，按 Tab 上方的反引号键释放。

## 4. 按任务继续阅读

- **理解观测和动作：**[Gym 接口](gym-interface.md)、[UnrealCV+](unrealcv.md)。
- **挑选场景：**[场景画廊](scene-gallery.md)、[环境列表](environment-list.md)、[环境命名规范](environment-naming-convention.md)。
- **控制实体与环境：**[可操控对象](playable-entities.md)、[导航系统](navigation-system.md)、[天气系统](weather-system.md)。
- **搭建实验：**[主动视觉追踪](active-visual-tracking.md)、[VLM 智能体](vlm-agent.md)、[人类演示](human-demonstration.md)。

## 新功能工作流

- [MuJoCo 机器人](mujoco.md)：物理职责划分、机器人策略、运动控制与视觉跑酷。
- [运行时 MCP](runtime-mcp.md)：连接打包运行时、发现工具并安全控制场景。
- [感知与运行时定制](perception-and-customization.md)：LiDAR、占据观测、相机传输、无人机与外部 3DGS/PAK 资产。

## 首次运行排错

| 现象 | 优先检查 |
| --- | --- |
| `ModuleNotFoundError` | 激活安装时使用的环境，用同一解释器的 `python -m pip` 安装。 |
| 找不到示例脚本 | 从仓库根目录运行，并确认脚本存在于当前分支；下方旧版脚本不适用于所有新分支。 |
| `UnrealEnv` 无效或找不到二进制包 | 执行上方路径检查，核对解压层级、平台与包版本。 |
| 环境名不存在或功能不可用 | 核对代码、二进制包、任务注册与地图名，参见[版本兼容](version-compatibility.md)。 |
| 连接失败 | 检查示例是否要求手动启动，以及是否有其他会话占用相同端口，参见[用户指南](user-guide.md)。 |

## 旧版 Notion 示例 {#legacy-demo-packages}

原 Notion 的 UE4/UE5 示例地图清单、截图、目录结构与历史命令，完整保留在[原始入门文档存档](notion/91c9ba4a-8b78-4db5-8f6f-c9920d1bc779.md)中。这些内容描述旧版发布，**不是当前推荐的执行路径**；使用当前代码分支时，请采用上方安装与启动流程。
