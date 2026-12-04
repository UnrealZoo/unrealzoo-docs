# 导入自定义资产

在**你自己的 Unreal Engine 项目**中将资产烹饪（Cook）并打包为 `.pak`，再加载到兼容的 UnrealZoo 二进制包中。本流程不需要下载可编辑的 UnrealZoo `.uproject`，也不提供 UnrealZoo 源资产。只应打包和分发你有权使用的内容。

> **必须匹配目标构建。** 当前推荐 **v3.1 代码 + UE5.7 包**，见[快速开始](getting-started.md)和[版本兼容](version-compatibility.md)。Cook 时须采用目标二进制的准确 UE 版本和操作系统/目标平台，并匹配所需插件依赖。Windows PAK 不是 Linux/macOS PAK；不能假定 UE5.6 Cook 的内容兼容 UE5.7。下方所有编辑器截图及 UE5.6/v3.0 路径均为**历史示例**，不是当前包清单。

## 快速开始

1. 创建与目标匹配的自有 UE 项目，将资产整理到 `Content/MyAssets/`。
2. 配置 Primary Asset Label 和分块、打包设置及 Asset Manager，再针对目标平台 Cook/打包。
3. 找到生成的自定义分块 PAK，复制到实际 UnrealZoo 包的 `Content/Paks/`，不要覆盖原有文件。
4. 按匹配的启动配置运行二进制。自动挂载/扫描**取决于具体打包构建**。
5. 检查挂载状态、解析后的包路径、资产发现及加载结果。仅在服务端支持时另行测试生成 Actor。

## 前置条件

- 已下载目标操作系统对应的 UnrealZoo 二进制包，且该包支持加载外部 PAK。
- 使用相同引擎版本、所需兼容插件/类的自有 UE 项目。Python 客户端无法补充服务端缺失的插件或原生类。
- 你有权 Cook 和使用的资产及其依赖。
- 基本熟悉 UE 资产创建、Cook 和打包。
- 可选 API 检查需要[UnrealCV](unrealcv.md)中匹配的 Python 环境（本文所述 v3.1 gym 环境使用 `unrealcv==1.3.2`）。PAK 指令是可选的 UnrealZoo 服务端扩展；公共核心插件或 Python 包不保证包含这些能力。

## 步骤 1. 创建 PAK 文件

遵循 Unreal Engine 的标准 Cook/打包流程，参阅 [Epic 运行时 PAK 教程](https://dev.epicgames.com/community/learning/tutorials/7Bj8/unreal-engine-example-project-loading-pak-files-at-runtime)和[当前 UnrealCV PAK 流程](https://docs.unrealcv.org/en/latest/tutorials/pak-workflow.html)。仅包含未 Cook 的编辑器资产的 PAK 不能替代针对目标平台 Cook 的内容。

### 1. 组织资产

在你自己的项目中，将待导出的资产放到专用文件夹：

```text
Content/
└── MyAssets/
    ├── Meshes/
    ├── Materials/
    ├── Textures/
    └── Characters/
```

Cook 时应包含所需材质、纹理、骨骼及其他依赖；打包前解决缺失引用。如果内容依赖目标二进制中不存在的原生类或插件，仅挂载 PAK 并不能使其可用。

### 2. 创建 Primary Asset Label

在内容浏览器（Content Browser）中：

```text
Right Click
 └── Miscellaneous
      └── Data Asset
           └── PrimaryAssetLabel
```

<figure class="uz-doc-figure"><img src="../assets/a36e2fa8b41d.jpg" alt="历史编辑器示例：创建 Data Asset" width="1400" height="1020" loading="lazy" decoding="async"></figure>

<figure class="uz-doc-figure"><img src="../assets/64a3c160678c.jpg" alt="历史编辑器示例：选择 PrimaryAssetLabel" width="622" height="470" loading="lazy" decoding="async"></figure>

创建新的标签资产：

<figure class="uz-doc-figure"><img src="../assets/e30d0e562dda.jpg" alt="历史编辑器示例：新建标签" width="1600" height="460" loading="lazy" decoding="async"></figure>

配置如下：

| 设置 | 值 |
| --- | --- |
| Chunk ID | `111`（仅为示例，请选择未占用的 ID） |
| Apply Recursively | Enabled（启用） |
| Cook Rule | Always Cook（始终 Cook） |

为每个自定义内容分块分配不同的正整数 Chunk ID，避免与目标包或其他自定义分块已使用的 ID 冲突。本流程将 `0` 留给基础内容；不能保证每个包中的 `111` 均未被占用。

<figure class="uz-doc-figure"><img src="../assets/ab157c882257.jpg" alt="历史编辑器示例：标签设置" width="1400" height="848" loading="lazy" decoding="async"></figure>

将资产添加到标签的 `Explicit Assets` / `Explicit Blueprints` 字段（不同编辑器版本的名称可能略有差异）。网格体、关卡等普通资产放入资产列表，角色/Actor 蓝图放入蓝图列表。同时确保所需依赖也经过 Cook。

<figure class="uz-doc-figure"><img src="../assets/1c7408e0e42c.jpg" alt="历史编辑器示例：显式资产列表" width="1018" height="432" loading="lazy" decoding="async"></figure>

### 3. 配置打包

打开：

```text
Edit
 └── Project Settings
      └── Packaging
```

<figure class="uz-doc-figure"><img src="../assets/0a95409e7073.jpg" alt="历史编辑器示例：Packaging 设置" width="1400" height="502" loading="lazy" decoding="async"></figure>

针对本文的独立 PAK 流程：

- 启用 **Use Pak File**。
- 启用 **Generate Chunks**。
- 禁用 **Use Io Store**。

不要假定复制 Io Store 构建中的 `.pak` 就能同时传入 `.utoc`/`.ucas` 容器内的内容。本文使用经过 Cook 的 PAK 分块，不是 Io Store 导入流程。

### 4. 配置 Asset Manager

打开：

```text
Edit
 └── Project Settings
      └── Asset Manager
```

按历史流程，为 `PrimaryAssetLabel` 条目禁用 **Is Editor Only**。确认项目的 Asset Manager 配置覆盖了所用标签和资产目录。

<figure class="uz-doc-figure"><img src="../assets/c9faf7802f3c.jpg" alt="历史编辑器示例：PrimaryAssetLabel 的 Asset Manager 设置" width="1400" height="1020" loading="lazy" decoding="async"></figure>

### 5. Cook 并打包项目

选择**与 UnrealZoo 二进制相同的目标平台**。Windows 的历史菜单示例如下：

```text
Platforms
 └── Windows
      └── Package Project
```

![历史编辑器示例：为 Windows 打包](../en/assets/154619852d6b.jpg)

选择输出目录：

![历史编辑器示例：选择输出目录](../en/assets/c92006ce3433.jpg)

等待 Cook 和打包结束：

![历史编辑器示例：打包进度](../en/assets/2eb2729a3658.jpg)

通过编辑器通知和打包日志确认成功。解决资产缺失、不支持的类及 Cook 错误后再继续。

![历史编辑器示例：打包完成](../en/assets/fe3b3c781674.jpg)

Linux 或 macOS 请使用相应平台的打包流程和必需工具链。对每个目标引擎/平台组合重新 Cook 和打包，不要只给 Windows PAK 改名。

### 6. 定位生成的 PAK

历史 Windows 输出布局如下：

```text
OutputPath/
└── Windows/
    └── YourProject/
        └── Content/
            └── Paks/
                └── pakchunk111-Windows.pak
```

实际项目名、平台名、分块名和文件名后缀取决于构建。选择标签对应的自定义分块，而非基础 `pakchunk0` 或整个打包应用。如果依赖被分配到其他分块，也要确认目标中具有这些依赖。

![历史 Windows 示例：生成的 PAK 文件](../en/assets/8418fdd89d5e.jpg)

## 步骤 2. 导入 UnrealZoo

### 1. 复制 PAK 文件

复制前停止目标应用。找到**实际解压包**中项目的 `Content/Paks/` 目录，将兼容的自定义 PAK 复制进去，保留原包文件。只要文件名、Chunk ID 和资产路径不冲突，就可以同时放置多个自定义分块。

以下仅为历史 UE5.6/v3.0.1 Windows 示例：

```text
UnrealZoo-UE5/
└── UnrealZoo_UE5_6_v3.0.1/
    └── Windows/
        └── UnrealZoo_UE5_6/
            └── Content/
                └── Paks/
                    └── pakchunk111-Windows.pak
```

不要在 UE5.7 包内创建这个旧路径；应以下载的目标构建的实际布局为准。显式 API 挂载也可使用 **UE 服务端机器**上其他可读位置；当服务端在远程机器时，仅提供 Python 客户端本地路径并不够。

### 2. 启动 UnrealZoo

使用[快速开始](getting-started.md)中匹配的配置正常启动二进制。如果构建实现了启动时发现功能，它可以搜索 `Content/Paks/`、挂载自定义 PAK 并扫描其资产。**并非所有二进制包都保证如此。** 应检查运行日志和 API 指令清单，不要把复制完成当作导入成功。

挂载仅使容器可访问。包路径解析、Asset Registry 扫描、资产成功加载以及生成 Actor 是不同的检查项。材质/纹理不是可独立生成的 Actor；关卡需要受支持的关卡加载流程，而不是 Actor 生成调用。

## 步骤 3. 验证挂载与资产可用性

### 1. 检查服务端能力与挂载状态

以下示例使用已核对源码的 `UnrealCvPlusAPI` 接口，而非 socket `Client` 上的便捷方法。安装方法及服务端/客户端区别见 [UnrealCV](unrealcv.md)。替换地址、端口和 PAK 路径；本例请使用不含空格的服务端路径。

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
# Linux 示例：'/home/user/CustomPaks/pakchunk111-Linux.pak'
if not api.is_pak_mounted(pak_path):
    print(api.mount_pak(pak_path, pak_order=0))
if not api.is_pak_mounted(pak_path):
    raise RuntimeError('PAK is not mounted; inspect the server log')
print(api.get_mounted_paks())
```

如果指令清单查询失败或缺少必需模板，请停止此可选流程并检查该包的能力说明。安装更新的客户端不会升级服务端。仅挂载成功既不代表资产加载成功，也不代表 Actor 生成成功。

### 2. 检查路径、扫描与加载

在同一 Python 会话中继续。将 `/Game/MyAssets` 和对象路径替换为 **PAK 实际解析出的路径**。文件系统路径、Unreal 包路径和对象路径各不相同；不能仅凭源项目文件夹名认定 `/Game/` 挂载有效。

当前在线文档提供以下可选诊断；仅当已连接的服务端暴露准确模板时使用：

```python
require_commands([
    'vget /pak/registered_paths [str]',
    'vget /pak/registered_status [str]',
])
print(api.client.request(f'vget /pak/registered_paths {pak_path}'))
print(api.client.request(f'vget /pak/registered_status {pak_path}'))
```

`registered_status` 报告包路径是否存在及是否可加载（`found|missing`、`loadable|not_loadable`）。较旧构建若无此能力，应使用日志及其支持的文件/资产检查指令；不要把诊断缺失解读为成功。源码支持的 `get_pak_files()` 和 `get_pak_assets_in_pak()` 还分别要求 `vget /pak/files [str]` 和 `vget /pak/assets_in_pak [str]`。

确认挂载和包路径映射后：

```python
print(api.scan_pak_assets('/Game/MyAssets', force_rescan=True))
print(api.get_pak_assets('/Game/MyAssets/*'))
asset_path = '/Game/MyAssets/Meshes/Chair.Chair'  # 替换为真实对象路径
print(api.load_pak_asset(asset_path))
```

确认预期资产出现在列表中并且加载无错误；空列表并不代表导入成功。当前 [PAK 参考](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html)将 `/pak/register` 定义为兼容性扫描别名，其 category 参数被忽略，**并不注册 AssetPool 类别**。不要据此指令或仅凭挂载推断 Gym 会自动采样这些资产；旧示例或文档字符串可能描述不同的行为。

### 3. 可选：验证可生成的资产

只使用目标服务端路径生成实现支持的资产类型（例如兼容的 Actor 蓝图或静态网格体），不要传入任意纹理、材质或关卡。沿用上面已验证的 `asset_path`，必要时替换：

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

Actor 列表检查只能确认存在，不能确认外观、碰撞、动画或任务集成正确。这些内容需要在运行场景中另行检查。仍有 Actor 或资产依赖内容时不要卸载；删除自定义 PAK 前应停止应用。

## 故障排查与依据

- **挂载失败：** 检查服务端文件存在性/读取权限、目标 UE/操作系统兼容性，以及该包是否支持外部 PAK。
- **已挂载但找不到资产：** 检查 PAK 挂载映射、区分大小写的路径、Cook 内容、依赖及扫描结果。
- **找到但不可加载/无法生成：** 检查准确对象路径、受支持的资产类型、引擎/插件/原生类兼容性和 Cook 日志。应针对目标重建内容，而非假定跨版本兼容。
- **已加载但 Gym 中不可用：** 挂载和扫描不会更新所有地图 JSON、资产池或任务配置。只能通过匹配构建支持的接口集成。

参考：[当前 PAK 流程](https://docs.unrealcv.org/en/latest/tutorials/pak-workflow.html)、[当前 PAK 指令语义](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/pak-commands.html)、[审计版本 UnrealCV 的 Python PAK 方法](https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/client/python/unrealcv/plus_api.py)、[路径生成实现](https://github.com/unrealcv/unrealcv/blob/67d466a246c7bacffab5392312b0746191fa5c10/client/python/unrealcv/api.py)，以及 [v3.1 外部内容兼容性说明](https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/example/new_features/README.md#6-dynamic-3dgs-environment-load)。最新在线诊断指令可能不同于已审计的 Git/客户端版本，应以连接的服务端指令清单为准。请在目标运行环境中验证挂载、加载与生成结果。
