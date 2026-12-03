# Runtime MCP

Runtime MCP connects an agent to a **running UnrealZoo world** for structured scene inspection and task control: discover actors, inspect native scene state, capture views, move cameras and characters, invoke reflected Blueprint functions, and place supported assets. It is a runtime service in **UnrealCV Dev For UnrealZoo**, not an Unreal Editor automation server and not a replacement for Gym's observation/action loop.

<!-- feature-media:mcp -->
## Original visual demonstrations

Original GIFs are embedded without frame truncation. Expand each screenshot gallery for the source views. These examples illustrate upstream demonstrations, not guaranteed capabilities of every runtime build.

### Complex-scene navigation

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/MCP_Scene_Nav_1080x576.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/MCP_Scene_Nav_1080x576.gif" alt="Complex-scene navigation" width="1024" height="576" loading="lazy" decoding="async"></a><figcaption>Complex-scene navigation</figcaption></figure>

<details><summary>Original screenshots (7)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/01_initial_first_person_sakura_spotted.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/01_initial_first_person_sakura_spotted.png" alt="First-person view: finding the sakura tree" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>First-person view: finding the sakura tree</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/02_first_sakura_reached.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/02_first_sakura_reached.png" alt="Reaching the first sakura tree" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Reaching the first sakura tree</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/03_second_sakura_close_range.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/03_second_sakura_close_range.png" alt="Reaching the second sakura tree" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Reaching the second sakura tree</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/04_detached_camera_front_framing.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/04_detached_camera_front_framing.png" alt="Detached camera: front framing" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Detached camera: front framing</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/05_detached_camera_left_framing.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/05_detached_camera_left_framing.png" alt="Detached camera: left framing" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Detached camera: left framing</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/06_detached_camera_right_framing.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/06_detached_camera_right_framing.png" alt="Detached camera: right framing" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Detached camera: right framing</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/complex_scene_navigation/07_final_character_and_sakura.png"><img src="../assets/feature-demos/mcp/examples/complex_scene_navigation/07_final_character_and_sakura.png" alt="Final character and sakura-tree capture" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Final character and sakura-tree capture</figcaption></figure>
</div>
</details>

### Multi-direction scene captioning

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/MCP_Scene_Caption_1080x576.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/MCP_Scene_Caption_1080x576.gif" alt="Multi-direction scene captioning" width="1080" height="576" loading="lazy" decoding="async"></a><figcaption>Multi-direction scene captioning</figcaption></figure>

<details><summary>Original screenshots (6)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/north.png"><img src="../assets/feature-demos/mcp/examples/scene_caption/north.png" alt="View: north" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>View: north</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/east.png"><img src="../assets/feature-demos/mcp/examples/scene_caption/east.png" alt="View: east" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>View: east</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/south.png"><img src="../assets/feature-demos/mcp/examples/scene_caption/south.png" alt="View: south" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>View: south</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/west.png"><img src="../assets/feature-demos/mcp/examples/scene_caption/west.png" alt="View: west" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>View: west</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/up.png"><img src="../assets/feature-demos/mcp/examples/scene_caption/up.png" alt="View: up" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>View: up</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_caption/down.png"><img src="../assets/feature-demos/mcp/examples/scene_caption/down.png" alt="View: down" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>View: down</figcaption></figure>
</div>
</details>

### Character appearance control

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/MCP_set_app_1080x576.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/MCP_set_app_1080x576.gif" alt="Character appearance control" width="1080" height="576" loading="lazy" decoding="async"></a><figcaption>Character appearance control</figcaption></figure>

<details><summary>Original screenshots (10)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_02361BD7497A7A2B.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_02361BD7497A7A2B.png" alt="Character appearance 1" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 1</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_0AFAD5F74A646BBB.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_0AFAD5F74A646BBB.png" alt="Character appearance 2" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 2</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_1770029B466F96B5.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_1770029B466F96B5.png" alt="Character appearance 3" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 3</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_220DDDD84A4CE6B4.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_220DDDD84A4CE6B4.png" alt="Character appearance 4" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 4</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_2666930E4792C594.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_2666930E4792C594.png" alt="Character appearance 5" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 5</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_288557AF4FE4C721.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_288557AF4FE4C721.png" alt="Character appearance 6" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 6</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_752B949D4BE1825E.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_752B949D4BE1825E.png" alt="Character appearance 7" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 7</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_91C39BDB47E3D6B2.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_91C39BDB47E3D6B2.png" alt="Character appearance 8" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 8</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_BD21E84447B2618F.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_BD21E84447B2618F.png" alt="Character appearance 9" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 9</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/change_character_appearance/scene_capture_camera0_EDE9EA1E4A5D8B99.png"><img src="../assets/feature-demos/mcp/examples/change_character_appearance/scene_capture_camera0_EDE9EA1E4A5D8B99.png" alt="Character appearance 10" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Character appearance 10</figcaption></figure>
</div>
</details>

### Scene generation and inspection

<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/artifacts/runtime_mcp_scene_generation.gif"><img src="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/artifacts/runtime_mcp_scene_generation.gif" alt="Scene generation and inspection" width="960" height="540" loading="lazy" decoding="async"></a><figcaption>Scene generation and inspection</figcaption></figure>

<details><summary>Original screenshots (7)</summary>
<div class="uz-demo-grid">
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/00_pre_generation_top_down.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/00_pre_generation_top_down.png" alt="Before generation: top-down view" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Before generation: top-down view</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/01_top_down.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/01_top_down.png" alt="After generation: top-down view" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>After generation: top-down view</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/02_x_positive_down_45.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/02_x_positive_down_45.png" alt="Evaluation from positive X" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Evaluation from positive X</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/03_x_negative_down_45.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/03_x_negative_down_45.png" alt="Evaluation from negative X" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Evaluation from negative X</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/04_y_positive_down_45.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/04_y_positive_down_45.png" alt="Evaluation from positive Y" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Evaluation from positive Y</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/05_y_negative_down_45.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/05_y_negative_down_45.png" alt="Evaluation from negative Y" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Evaluation from negative Y</figcaption></figure>
<figure class="uz-demo"><a href="https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/examples/scene_generation_demo/images/06_hero_view.png"><img src="../assets/feature-demos/mcp/examples/scene_generation_demo/images/06_hero_view.png" alt="Generated street-side rest point" width="640" height="360" loading="lazy" decoding="async"></a><figcaption>Generated street-side rest point</figcaption></figure>
</div>
</details>

[Original scene-generation video](https://raw.githubusercontent.com/unrealcv/unrealcv-runtime-mcp/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/artifacts/runtime_mcp_scene_generation.mp4)
<!-- /feature-media:mcp -->

## Availability and prerequisites

- Use a supported UnrealZoo package with Runtime MCP enabled. The gym `v3.1` README advertises Runtime MCP with the UE5.7 full package; this does **not** establish the transport or tools present in every downloadable patch. Follow [Getting started](getting-started.md) for package selection, then verify the actual listener and capabilities below.
- Run the package on a graphics-capable machine with a loaded world. Installing `unrealcv` or `unrealzoo-gym` alone does not install or start this service.
- Use an MCP client supporting **Streamable HTTP** for current builds, or `curl` for the protocol checks below. No Python MCP package is required by the current documented connection workflow.
- The [public Runtime MCP repository](https://github.com/unrealcv/unrealcv-runtime-mcp) contains reference material and examples, **not the Unreal Engine C++ server**. The server is distributed with supported environments and is not included in the open-source UnrealCV plugin. There is no public server build recipe or standalone server-start CLI in the inspected repository.

!!! warning "Transport depends on the build"
    The current public repository documents **Streamable HTTP** at `http://127.0.0.1:29998/mcp`. The [hosted UnrealCV Runtime MCP page](https://docs.unrealcv.org/en/latest/unrealcv_plus/runtime-mcp.html) still describes an older **UnrealCV-framed TCP** service on the same port and a Python example client. These are different wire protocols. Do not send raw UnrealCV frames to an HTTP listener, or assume that HTTP configuration works on an older package. The current repository snapshot does not contain `examples/runtime_mcp_client.py` or `skills/unrealcv-runtime-mcp`; do not copy those older file-based instructions into a current checkout.

## 1. Start the environment and check the listener

Extract the supported package and start its executable normally. For example, the Windows executable layout recognized by the gym source is shown below; replace the package directory with the one you extracted:

```powershell
& 'D:\path\to\package\Windows\UnrealZoo_UE5_7\Binaries\Win64\UnrealZoo_UE5_7.exe'
```

On other platforms, use the launcher supplied by the matching package rather than renaming a Windows executable. Load the intended map before discovery. This launches the environment, **not a separate Python MCP server**. Neither the public repository nor the inspected gym source supplies a universal Runtime MCP enable/port command-line switch; use an MCP-enabled build and its package instructions rather than inventing a flag.

Inspect the runtime log. The older documented readiness marker is `Runtime MCP server listening on port 29998`; it confirms a listener, not which transport is implemented. For a current HTTP build, verify the endpoint using the initialization request in the next section. Do not confuse this service with the ordinary UnrealCV command socket: changing `[UnrealCV.Core] Port` in `unrealcv.ini` does not document or prove a Runtime MCP port change.

Keep one intended environment on the endpoint. With an agent in a container or on another machine, `127.0.0.1` refers to the agent's own host/network namespace, not automatically the simulator. Prefer a trusted tunnel or equivalent private connectivity; do not expose the listener publicly.

## 2. Configure a current HTTP MCP client

The public repository supplies this configuration for clients accepting `.mcp.json`-style settings. Merge it with the client's existing settings rather than overwriting unrelated servers:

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

For Codex, the upstream example uses `~/.codex/config.toml`:

```toml
[mcp_servers.unrealcv]
url = "http://127.0.0.1:29998/mcp"
enabled = true
```

Configuration-file location and permission prompts depend on the client. This is a direct HTTP connection: there is no documented `pip install` command, stdio launch command, or local bridge to insert into this configuration.

### Verify the protocol without an agent

The current repository advertises JSON-RPC 2.0 over Streamable HTTP, protocol versions `2025-11-25`, `2025-06-18`, `2025-03-26`, and `2024-11-05`, JSON responses, SSE `message` events, and the `Mcp-Session-Id` / `Mcp-Protocol-Version` headers. The following Bash example requests one advertised version:

```bash
curl -i -N http://127.0.0.1:29998/mcp \
  -H 'Content-Type: application/json' \
  -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-03-26","capabilities":{},"clientInfo":{"name":"unrealzoo-check","version":"1.0"}}}'
```

Read the negotiated `protocolVersion` in the response. If the server returns `Mcp-Session-Id`, retain that value for subsequent requests. Complete initialization, then list the tools (replace `SESSION_ID` with that returned value; omit its header if the server did not issue one):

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

Use the negotiated version in the header if it differs. With SSE, read the JSON-RPC payload in the event data; a streaming connection may stay open. A normal MCP client manages initialization and session headers for you. These are protocol request examples, not captured responses from a tested UnrealZoo session.

## 3. Discover first, then inspect

Run `tools/list` after every environment/build change. Inspect each tool's `inputSchema`, required fields and limits; the **connected runtime is authoritative**, not a screenshot, Python method, or static tool count. Client interfaces may normalize displayed names (for example, dots to underscores); use the exact server-provided name in raw `tools/call` requests.

A small inspection workflow is:

1. Call `scene.overview` with a bounded radius and actor count. Radius and world-space positions are in **centimeters**.
2. Select an exact runtime actor name from the result. Call `scene.inspect_actor` to inspect its transform, bounds, tags and components. Never substitute an asset path for a runtime actor name.
3. Use `perception.snapshot` when available for native line-of-sight, nearby-object and navigation information. Native state is not equivalent to what an image-only agent could observe.
4. Only then request a small `scene.capture_view` if visual evidence is needed. Check the returned capture metadata and path rather than assuming an image was delivered inline.

For example, send this `tools/call` payload using the same HTTP headers and session as above (or enter the name and arguments in your MCP client):

```json
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"scene.overview","arguments":{"radius":2500,"max_actors":20}}}
```

After replacing `ACTOR_FROM_OVERVIEW` with a returned actor name:

```json
{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"scene.inspect_actor","arguments":{"actor":"ACTOR_FROM_OVERVIEW"}}}
```

If the live capture schema supports these arguments:

```json
{"jsonrpc":"2.0","id":5,"method":"tools/call","params":{"name":"scene.capture_view","arguments":{"camera_id":0,"source":"mqrc","width":640,"height":360}}}
```

The public reference describes `mvrc` as the main viewport backbuffer and `mqrc` as an independently configurable renderer that may need warmup. Captures are saved as PNG files on the **runtime machine** in its temporary directory, with path, dimensions, renderer, MIME type and byte count in the result. A remote client cannot assume that returned path exists locally; arrange trusted file access separately. Keep image requests small and obey the live schema's limits.

## 4. Extend to task control safely

The [tool reference](https://github.com/unrealcv/unrealcv-runtime-mcp/blob/main/reference.md) describes these workflows; availability remains build-dependent:

| Goal | Discovery and action | Verification / limitation |
| --- | --- | --- |
| Camera composition | Inspect components; use `camera.get_pose`, `camera.look_at` or `camera.frame_bounds`. | Query pose and capture again. Camera changes affect subsequent observations. |
| Follow a character | `camera.follow_actor` requires an exact actor and case-sensitive `camera_component`. | It changes the view target, not possession or movement control. `FPS Camera` / `TPS Camera` are tested SmartLocomotion names, not universal defaults. |
| Navigate a character | Inspect the actor/controller; use `character.ensure_ai_controller`, `character.nav_area` and `character.navigate` only after approval. | Requires a valid NavMesh, navigation area, AIController and reachable goal. Setting the sampling area does not build a NavMesh. Check `character.movement_state` for actual displacement, not just a successful call. |
| Change appearance | Discover the exact function and parameters using `blueprint.inspect_api`, then use `blueprint.call`. | `set_app(NewParam)` is an upstream character example, not an API guaranteed on arbitrary actors. Query/inspect and capture the result. |
| Generate a scene | Search assets, inspect bounds, raycast ground and check the region before `spawn.from_asset`. | Use supported settling/overlap options from the schema, then `spawn.validate_placement`. Record generated actor names; rollback only approved targets. |

For a reproducible pattern, the upstream [scene-generation example](https://github.com/unrealcv/unrealcv-runtime-mcp/tree/main/examples/scene_generation_demo) publishes tool schemas, requests, responses and a manifest. Its asset paths and coordinates belong to that demonstration; discover suitable assets and geometry in your own map instead of replaying it blindly.

### Raw UnrealCV commands

Prefer structured tools. For functionality not wrapped by a dedicated tool, discover the connected command dispatcher using `unrealcv.list_cmd`, then `unrealcv.describe_command` with the exact command/template before `unrealcv.exec`:

```json
{"jsonrpc":"2.0","id":6,"method":"tools/call","params":{"name":"unrealcv.exec","arguments":{"command":"vget /unrealcv/status"}}}
```

This status query is an inspection example, not a blanket approval for arbitrary commands. See the [open-source command reference](https://docs.unrealcv.org/en/latest/reference/commands.html) and the separate [development command reference](https://docs.unrealcv.org/en/latest/unrealcv_plus/reference/commands.html). A command's presence in a Python API or development document does not prove support in your binary.

## Permissions and trust boundary

Treat the endpoint as a control interface to the simulator, not a read-only knowledge service. The public connection examples do not establish authentication, TLS, per-tool authorization, or a safety sandbox. Local binding alone is not a permission system.

- Start with inspection tools and bounded queries. Capturing views writes files; asset information queries can load assets. Do not equate “inspection” with zero resource use.
- Require explicit task-level approval before moving cameras/actors, spawning, changing physics/controllers, invoking Blueprint functions, or executing mutating raw commands. Seek separate confirmation for destruction, broad changes or cleanup outside the task's generated actors.
- Reflected functions and raw command strings can cross the intended tool-level safety boundary. Do not auto-approve them based only on a friendly tool name or an untrusted scene/asset label.
- Record calls, arguments and generated actor names. Read back the affected pose/state or placement after changes. Coordinate with Gym users: concurrent camera, movement or world edits can invalidate observations and experiments.

## Troubleshooting and support checks

| Symptom | Check / next step |
| --- | --- |
| Connection refused / timeout | Confirm the intended environment is running, a world is loaded, and the listener is enabled. Check host/network namespace, firewall and port conflicts. Installing a client does not create a listener. |
| HTTP request fails or produces non-HTTP data | Check whether this is the older framed-TCP build. Port `29998` alone does not identify the protocol. Match the package's transport; do not assume an HTTP bridge exists. |
| HTTP error or lost session | Inspect the actual HTTP/RPC error, negotiated protocol version, endpoint path and session headers. Reinitialize after a runtime restart; do not reuse an old session blindly. |
| Unknown tool / invalid arguments | Refresh `tools/list`; use exact names and required schema fields. A static reference or normalized client label can differ from the live server. |
| Actor, asset or Blueprint function not found | Rediscover in the current world. Distinguish runtime actor names, full asset object paths, component names and reflected parameter names. |
| Movement call succeeds but actor stays still | Check `character.movement_state`, controller, physics, NavMesh and goal reachability. Following a camera does not possess the actor. |
| Capture missing / wrong view | Check camera ID, renderer support, warmup, returned runtime-side path and dimensions. Do not assume the remote path is locally accessible. |

An HTTP success status is not proof that a tool succeeded: inspect the JSON-RPC error or tool result (including `isError` where supplied), then verify the relevant runtime state. Exact error strings and supported tools cannot be guaranteed from the closed server implementation.

## Sources and validation scope

This guide reconciles the current [Runtime MCP repository](https://github.com/unrealcv/unrealcv-runtime-mcp/tree/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3), its [tool reference](https://github.com/unrealcv/unrealcv-runtime-mcp/blob/02d6e328c46689ef6c5a85e86d5a35fb4a74e9e3/reference.md), the [gym feature announcement](https://github.com/UnrealZoo/unrealzoo-gym/blob/01f56d4180c8dba2f5ca65430a61cb59e76b2ba0/README.md), and the older [hosted UnrealCV guide](https://docs.unrealcv.org/en/latest/unrealcv_plus/runtime-mcp.html). Source/configuration/schema checks are not a simulator smoke test: no Unreal Engine session, tool execution, navigation or capture was exercised for this documentation audit.
