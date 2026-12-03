# 运行时 MCP

Runtime MCP 将智能体连接到**正在运行的 UnrealZoo 世界**，用于结构化场景检查和任务控制：发现 Actor、检查原生场景状态、采集视图、移动相机与角色、调用反射暴露的蓝图函数，以及放置受支持的资源。它属于 **UnrealCV Dev For UnrealZoo** 的运行时服务，不是 Unreal Editor 自动化服务器，也不替代 Gym 的观测／动作循环。

<!-- feature-media:mcp -->
## 原始图像与动画演示

保留原始 GIF，不截断动画帧；展开各组截图可查看原始视角。这些素材展示上游示例，不代表所有运行时构建均具备相同能力。

### 复杂场景导航

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/MCP_Scene_Nav_1080x576.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/MCP_Scene_Nav_1080x576.gif" alt="复杂场景导航" width="1024" height="576" loading="lazy" decoding="async"></a><figcaption>复杂场景导航</figcaption></figure>

<details><summary>查看原始截图 (7)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/01_initial_first_person_sakura_spotted.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/01_initial_first_person_sakura_spotted.png" alt="第一人称视图：发现樱花树" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>第一人称视图：发现樱花树</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/02_first_sakura_reached.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/02_first_sakura_reached.png" alt="抵达第一棵樱花树" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>抵达第一棵樱花树</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/03_second_sakura_close_range.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/03_second_sakura_close_range.png" alt="近距离抵达第二棵樱花树" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>近距离抵达第二棵樱花树</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/04_detached_camera_front_framing.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/04_detached_camera_front_framing.png" alt="分离相机：正面构图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>分离相机：正面构图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/05_detached_camera_left_framing.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/05_detached_camera_left_framing.png" alt="分离相机：左侧构图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>分离相机：左侧构图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/06_detached_camera_right_framing.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/06_detached_camera_right_framing.png" alt="分离相机：右侧构图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>分离相机：右侧构图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/07_final_character_and_sakura.png"><img src="../../assets/feature-demos/mcp/examples/complex_scene_navigation/07_final_character_and_sakura.png" alt="最终角色与樱花树合影" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>最终角色与樱花树合影</figcaption></figure>
</div>
</details>

### 多方向场景描述

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/MCP_Scene_Caption_1080x576.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/MCP_Scene_Caption_1080x576.gif" alt="多方向场景描述" width="1080" height="576" loading="lazy" decoding="async"></a><figcaption>多方向场景描述</figcaption></figure>

<details><summary>查看原始截图 (6)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/north.png"><img src="../../assets/feature-demos/mcp/examples/scene_caption/north.png" alt="视角：北" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>视角：北</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/east.png"><img src="../../assets/feature-demos/mcp/examples/scene_caption/east.png" alt="视角：东" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>视角：东</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/south.png"><img src="../../assets/feature-demos/mcp/examples/scene_caption/south.png" alt="视角：南" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>视角：南</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/west.png"><img src="../../assets/feature-demos/mcp/examples/scene_caption/west.png" alt="视角：西" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>视角：西</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/up.png"><img src="../../assets/feature-demos/mcp/examples/scene_caption/up.png" alt="视角：上" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>视角：上</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/down.png"><img src="../../assets/feature-demos/mcp/examples/scene_caption/down.png" alt="视角：下" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>视角：下</figcaption></figure>
</div>
</details>

### 角色外观切换

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/MCP_set_app_1080x576.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/MCP_set_app_1080x576.gif" alt="角色外观切换" width="1080" height="576" loading="lazy" decoding="async"></a><figcaption>角色外观切换</figcaption></figure>

<details><summary>查看原始截图 (10)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_02361BD7497A7A2B.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_02361BD7497A7A2B.png" alt="角色外观 1" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 1</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_0AFAD5F74A646BBB.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_0AFAD5F74A646BBB.png" alt="角色外观 2" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 2</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_1770029B466F96B5.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_1770029B466F96B5.png" alt="角色外观 3" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 3</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_220DDDD84A4CE6B4.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_220DDDD84A4CE6B4.png" alt="角色外观 4" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 4</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_2666930E4792C594.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_2666930E4792C594.png" alt="角色外观 5" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 5</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_288557AF4FE4C721.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_288557AF4FE4C721.png" alt="角色外观 6" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 6</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_752B949D4BE1825E.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_752B949D4BE1825E.png" alt="角色外观 7" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 7</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_91C39BDB47E3D6B2.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_91C39BDB47E3D6B2.png" alt="角色外观 8" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 8</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_BD21E84447B2618F.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_BD21E84447B2618F.png" alt="角色外观 9" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 9</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_EDE9EA1E4A5D8B99.png"><img src="../../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_EDE9EA1E4A5D8B99.png" alt="角色外观 10" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>角色外观 10</figcaption></figure>
</div>
</details>

### 场景生成与多视角检查

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/artifacts/runtime_mcp_scene_generation.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/artifacts/runtime_mcp_scene_generation.gif" alt="场景生成与多视角检查" width="960" height="540" loading="lazy" decoding="async"></a><figcaption>场景生成与多视角检查</figcaption></figure>

<details><summary>查看原始截图 (7)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/00_pre_generation_top_down.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/00_pre_generation_top_down.png" alt="生成前：俯视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>生成前：俯视图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/01_top_down.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/01_top_down.png" alt="生成后：俯视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>生成后：俯视图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/02_x_positive_down_45.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/02_x_positive_down_45.png" alt="X 正方向评估视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>X 正方向评估视图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/03_x_negative_down_45.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/03_x_negative_down_45.png" alt="X 负方向评估视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>X 负方向评估视图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/04_y_positive_down_45.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/04_y_positive_down_45.png" alt="Y 正方向评估视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Y 正方向评估视图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/05_y_negative_down_45.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/05_y_negative_down_45.png" alt="Y 负方向评估视图" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Y 负方向评估视图</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/06_hero_view.png"><img src="../../assets/feature-demos/mcp/examples/scene_generation_demo/images/06_hero_view.png" alt="生成的街边休憩点" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>生成的街边休憩点</figcaption></figure>
</div>
</details>

[原始场景生成视频](https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/artifacts/runtime_mcp_scene_generation.mp4)
<!-- /feature-media:mcp -->

## 可用范围与前置条件

- 使用已启用 Runtime MCP 的受支持 UnrealZoo 包。gym 的 `v3.1` README 将 Runtime MCP 列为 UE5.7 完整包的功能；这**不能**证明每个可下载补丁包的传输方式或工具集合。先按[快速开始](getting-started.md)选择环境包，再按下文检查实际监听服务和能力。
- 在具备图形运行条件的机器上启动环境包并加载世界。仅安装 `unrealcv` 或 `unrealzoo-gym` 不会安装或启动此服务。
- 当前构建使用支持 **Streamable HTTP** 的 MCP 客户端，也可用 `curl` 执行下文的协议检查。当前文档给出的连接流程不要求安装 Python MCP 包。
- [Runtime MCP 公共仓库](https://github.com/unrealcv/unrealcv-runtime-mcp)提供参考资料和示例，**不包含 Unreal Engine C++ 服务端**。服务端随受支持环境分发，不包含在开源 UnrealCV 插件中。已检查的仓库没有公开的服务端构建流程，也没有独立的服务端启动 CLI。

!!! warning "传输方式取决于构建版本"
    当前公共仓库记录的是 `http://127.0.0.1:29998/mcp` 上的 **Streamable HTTP**。[UnrealCV 在线 Runtime MCP 页面](https://docs.unrealcv.org/en/latest/unrealcv_plus/runtime-mcp.html)仍描述同一端口上的旧版 **UnrealCV 分帧 TCP** 服务及 Python 示例客户端。两者的线上协议不同。不要向 HTTP 监听器发送原始 UnrealCV 帧，也不要认为 HTTP 配置适用于旧包。当前仓库快照中没有 `examples/runtime_mcp_client.py` 或 `skills/unrealcv-runtime-mcp`；不要在当前检出版本中直接套用这些旧版文件操作说明。

## 1. 启动环境并检查监听服务

解压受支持的环境包，正常启动其中的可执行文件。例如，gym 源码识别的 Windows 可执行文件布局如下；请将包目录替换为实际解压位置：

```powershell
& 'D:\path\to\package\Windows\UnrealZoo_UE5_7\Binaries\Win64\UnrealZoo_UE5_7.exe'
```

其他平台应使用匹配环境包附带的启动器，不要通过重命名 Windows 可执行文件来启动。发现能力之前先加载目标地图。这里启动的是环境，**不是另一个 Python MCP 服务器**。公共仓库和已检查的 gym 源码均未提供通用的 Runtime MCP 启用／端口命令行开关；请使用已启用 MCP 的构建及其包内说明，不要臆造启动参数。

检查运行日志。旧版文档记录的就绪标志为 `Runtime MCP server listening on port 29998`；它能说明存在监听服务，却不能说明传输协议。对于当前 HTTP 构建，请用下一节的初始化请求验证端点。不要将此服务与普通 UnrealCV 命令套接字混淆：修改 `unrealcv.ini` 中的 `[UnrealCV.Core] Port` 并不是有文档依据的 Runtime MCP 端口配置方法，也不能证明其端口已改变。

确保端点对应唯一的目标环境。若智能体位于容器或另一台机器中，`127.0.0.1` 指向智能体自身的主机／网络命名空间，并不自动指向模拟器。优先使用可信隧道或等效的私有连接，不要将监听服务暴露到公网。

## 2. 配置当前 HTTP MCP 客户端

公共仓库为接受 `.mcp.json` 风格设置的客户端提供了以下配置。应合并到现有设置中，不要覆盖其他服务器配置：

```json
{
  "mcpServers": {
    "unrealcv": {
      "type": "http",
      "url": "http://127.0.0.1:29998/mcp",
      "disabled": false
    }
  }
}
```

对于 Codex，上游示例使用 `~/.codex/config.toml`：

```toml
[mcp_servers.unrealcv]
url = "http://127.0.0.1:29998/mcp"
enabled = true
```

配置文件位置和权限确认方式由客户端决定。这是直接 HTTP 连接：没有文档要求在该配置中插入 `pip install` 命令、stdio 启动命令或本地桥接程序。

### 不通过智能体检查协议

当前仓库声明支持 Streamable HTTP 上的 JSON-RPC 2.0，协议版本包括 `2025-11-25`、`2025-06-18`、`2025-03-26` 和 `2024-11-05`，响应格式包括 JSON 和 SSE `message` 事件，并使用 `Mcp-Session-Id`／`Mcp-Protocol-Version` 请求头。以下 Bash 示例请求其中一个已声明支持的版本：

```bash
curl -i -N http://127.0.0.1:29998/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"unrealzoo-check","version":"1.0"}}}'
```

读取响应中协商得到的 `protocolVersion`。如果服务端返回 `Mcp-Session-Id`，请保留该值用于后续请求。完成初始化后列出工具（将 `SESSION_ID` 替换为实际返回值；若服务端未分配该值，则省略对应请求头）：

```bash
curl -i -N http://127.0.0.1:29998/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Mcp-Protocol-Version: 2025-03-26' \
  -H 'Mcp-Session-Id: SESSION_ID' \
  -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'

curl -i -N http://127.0.0.1:29998/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -H 'Mcp-Protocol-Version: 2025-03-26' \
  -H 'Mcp-Session-Id: SESSION_ID' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}'
```

如果协商版本不同，请相应修改请求头。使用 SSE 时，从事件数据中读取 JSON-RPC 内容；流式连接可能保持开启。常规 MCP 客户端会自动管理初始化及会话请求头。这些是协议请求示例，不是经过 UnrealZoo 会话测试后采集的响应。

## 3. 先发现能力，再检查场景

每次切换环境／构建后都应运行 `tools/list`。检查各工具的 `inputSchema`、必填字段和限制；**当前运行时才是权威依据**，不能以截图、Python 方法或静态工具数量代替。客户端可能会规范化显示名称（例如将点替换为下划线）；原始 `tools/call` 请求必须使用服务端提供的准确名称。

一个小范围检查流程如下：

1. 调用 `scene.overview`，限制搜索半径和 Actor 数量。半径与世界坐标的单位均为**厘米**。
2. 从结果中选择准确的运行时 Actor 名称，调用 `scene.inspect_actor` 检查其变换、包围盒、标签和组件。不要用资源路径替代运行时 Actor 名称。
3. 若存在 `perception.snapshot`，可用它查询原生视线、附近物体及导航信息。原生状态不等同于仅依赖图像的智能体可获得的观测。
4. 只有需要视觉证据时，再调用小尺寸的 `scene.capture_view`。检查返回的采集元数据和路径，不要假设图像会内嵌返回。

例如，使用与前文相同的 HTTP 请求头和会话发送以下 `tools/call` 内容（也可在 MCP 客户端中输入工具名称及参数）：

```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"scene.overview","arguments":{"radius":2500,"max_actors":20}}}
```

将 `ACTOR_FROM_OVERVIEW` 替换为结果中的 Actor 名称后：

```json
{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"scene.inspect_actor","arguments":{"actor":"ACTOR_FROM_OVERVIEW"}}}
```

若在线采集工具的结构定义支持以下参数：

```json
{"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"scene.capture_view","arguments":{"camera_id":0,"source":"mqrc","width":640,"height":360}}}
```

公共参考资料将 `mvrc` 描述为主视口后备缓冲区，将 `mqrc` 描述为可独立配置、可能需要预热的渲染器。截图以 PNG 文件保存到**运行时机器**的临时目录，结果包含路径、尺寸、渲染器、MIME 类型和字节数。远程客户端不能假设该路径存在于本地，需另行安排可信的文件访问方式。保持图像请求较小，并遵守在线结构定义的限制。

## 4. 安全扩展到任务控制

[工具参考](https://github.com/unrealcv/unrealcv-runtime-mcp/blob/main/reference.md)描述了以下工作流；实际可用性仍取决于构建版本：

| 目标 | 发现与操作 | 验证／限制 |
| --- | --- | --- |
| 相机构图 | 检查组件，使用 `camera.get_pose`、`camera.look_at` 或 `camera.frame_bounds`。 | 再查询姿态并采集图像。相机变化会影响后续观测。 |
| 跟随角色 | `camera.follow_actor` 要求准确的 Actor 名称和区分大小写的 `camera_component`。 | 仅改变视图目标，不改变占有关系或移动控制。`FPS Camera`／`TPS Camera` 是已测试 SmartLocomotion 角色的名称，并非通用默认值。 |
| 角色导航 | 检查 Actor／控制器；仅在批准后使用 `character.ensure_ai_controller`、`character.nav_area` 和 `character.navigate`。 | 需要有效的 NavMesh、导航采样区域、AIController 和可达目标。设置采样区域不会构建 NavMesh。用 `character.movement_state` 检查实际位移，不能只看调用成功。 |
| 修改外观 | 用 `blueprint.inspect_api` 发现准确的函数与参数，再调用 `blueprint.call`。 | `set_app(NewParam)` 是上游角色示例，并非任意 Actor 都具备的 API。查询／检查并采集结果。 |
| 生成场景 | 在 `spawn.from_asset` 之前搜索资源、检查包围盒、向下射线探测地面并检查区域。 | 根据在线结构定义使用受支持的落地／重叠选项，再调用 `spawn.validate_placement`。记录生成的 Actor 名称，只回滚已获批准的目标。 |

上游[场景生成示例](https://github.com/unrealcv/unrealcv-runtime-mcp/tree/main/examples/scene_generation_demo)发布了工具结构定义、请求、响应和清单，可用于参考可复现的流程。其资源路径与坐标属于该演示；应在自己的地图中发现合适的资源和几何信息，而不是盲目重放。

### 原始 UnrealCV 命令

优先使用结构化工具。若某项功能没有专用工具封装，应先用 `unrealcv.list_cmd` 发现当前命令分发器，再通过 `unrealcv.describe_command` 检查准确的命令／模板，最后才使用 `unrealcv.exec`：

```json
{"jsonrpc":"2.0","id":6,"method":"tools/call","params":{"name":"unrealcv.exec","arguments":{"command":"vget /unrealcv/status"}}}
```

这条状态查询只是检查示例，并不代表任意命令都已获批准。请分别查阅[开源命令参考](https://docs.unrealcv.org/en/latest/reference/commands.html)和[开发版命令参考](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/commands.html)。Python API 或开发文档中出现某条命令，并不能证明当前二进制支持它。

## 权限与信任边界

应将端点视为模拟器的控制接口，而不是只读知识服务。公共连接示例并不能证明存在身份认证、TLS、逐工具授权或安全沙箱。仅绑定本机地址并不构成权限系统。

- 从检查工具和有界查询开始。截图会写入文件，资源信息查询可能加载资源；不要将“检查”理解为不消耗任何资源。
- 移动相机／Actor、生成对象、更改物理／控制器、调用蓝图函数或执行修改状态的原始命令之前，需要明确的任务级批准。销毁对象、大范围更改或清理本任务生成 Actor 以外的对象时，应另行确认。
- 反射函数和原始命令字符串可能突破预期的工具级安全边界。不要仅凭友好的工具名称或不可信的场景／资源标签自动批准。
- 记录调用、参数和生成的 Actor 名称。更改后读回相关姿态／状态或放置结果。与 Gym 使用者协调：并发修改相机、移动或世界状态可能使观测和实验失效。

## 故障排查与能力检查

| 现象 | 检查／后续操作 |
| --- | --- |
| 连接被拒绝／超时 | 确认目标环境正在运行、世界已加载且监听服务已启用。检查主机／网络命名空间、防火墙及端口冲突。安装客户端不会创建监听服务。 |
| HTTP 请求失败或收到非 HTTP 数据 | 检查是否为旧版分帧 TCP 构建。仅凭端口 `29998` 无法判断协议。匹配环境包的传输方式，不要假设存在 HTTP 桥接。 |
| HTTP 错误或会话丢失 | 检查实际 HTTP／RPC 错误、协商的协议版本、端点路径和会话请求头。运行时重启后重新初始化，不要盲目复用旧会话。 |
| 未知工具／参数无效 | 刷新 `tools/list`，使用准确名称及结构定义中的必填字段。静态参考或客户端规范化标签可能与在线服务不同。 |
| 找不到 Actor、资源或蓝图函数 | 在当前世界重新发现。区分运行时 Actor 名称、完整资源对象路径、组件名称和反射参数名称。 |
| 移动调用成功但 Actor 不动 | 检查 `character.movement_state`、控制器、物理状态、NavMesh 和目标可达性。跟随相机不等于占有 Actor。 |
| 截图缺失／视图不符 | 检查相机 ID、渲染器支持、预热、返回的运行时路径和尺寸。不要假设远程路径可在本地访问。 |

HTTP 成功状态并不能证明工具执行成功：还需检查 JSON-RPC 错误或工具结果（包括存在时的 `isError`），再验证相关运行时状态。由于服务端实现未公开，无法据此保证具体错误字符串或支持的工具集合。

## 来源与验证范围

本指南综合核对了当前 [Runtime MCP 仓库](https://github.com/unrealcv/unrealcv-runtime-mcp/tree/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3)、其[工具参考](https://github.com/unrealcv/unrealcv-runtime-mcp/blob/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/reference.md)、[gym 功能公告](https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/README.md)和较旧的 [UnrealCV 在线指南](https://docs.unrealcv.org/en/latest/unrealcv_plus/runtime-mcp.html)。源码、配置和结构定义检查不等于模拟器冒烟测试：此次文档审计没有运行 Unreal Engine 会话、执行工具、测试导航或采集图像。
