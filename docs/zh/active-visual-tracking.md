# 主动视觉跟踪

✨我们使用具身视觉跟踪任务来评测具身视觉 agent 在复杂动态环境中的表现。

## 简介：

具身视觉跟踪是一项具有挑战性的任务，要求 agent 在 3D 环境中动态跟随移动目标，利用第一人称视觉并与周围环境持续交互。我们依托 UnrealZoo 平台，在真实且不断变化的条件下对 agent 进行评测，以评估其在不同场景中的鲁棒性、适应性和泛化能力。

UnrealZoo 提供了大量照片级真实、丰富多样的环境，作为具身 AI agent 的试验场。多样的场景和 agent 使研究人员能够将具身 AI 的能力推向新的高度，在超越简单室内导航的场景中进行测试。

### UnrealZoo 面向具身视觉跟踪的关键特性

- **照片级真实动态环境：** 旨在模拟一系列真实世界挑战，包括遮挡、动态光照、不规则地形和多层结构。

- **多 Agent 场景：** Agent 必须在包含多个移动 agent 和物体的动态环境中导航并跟踪目标，促进面向救援任务或监控等应用的协同跟踪。

- **可定制环境 API：** 我们改进后的 API 使用户能够轻松设置复杂的跟踪任务以及 agent 与其环境之间的交互，包括用于控制频率调节的时间膨胀 wrapper。

- **数据采集 API：** 用户可以使用 UnrealCV+ 直接从环境中采集视觉数据集，支持颜色、物体掩码、表面法线和深度数据的捕获。

## 在 UnrealZoo 中评测跟踪 Agent

以下是跟踪 agent 在四类场景中第一人称视角的示例：

同类示例在电脑端每行四个，平板和普通手机自动调整为 2 × 2，极窄屏切换为单列。GIF 统一缩放为 256 × 256 像素、10 fps，保留原始演示的完整时长。[查看完整分辨率演示](notion/7df1c9d9-fc7c-4ea6-8f4b-62720c4f6945.md)。

### 室内场景

Agent 需要应对频繁的低矮障碍物和狭窄通道，考验其遮挡处理能力和精确运动能力。

<div class="uz-avt-grid" data-category="interior">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_1.gif" alt="地下停车场" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>地下停车场</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_2.gif" alt="地堡" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>地堡</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_3.gif" alt="灵魂洞穴" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>灵魂洞穴</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_4.gif" alt="仓库" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>仓库</figcaption>
  </figure>
</div>

### 宫殿场景

Agent 面对多层结构和复杂设计，掌握空间感知能力至关重要。

<div class="uz-avt-grid" data-category="palaces">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_1.gif" alt="黄铜花园" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>黄铜花园</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_2.gif" alt="东方园林" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>东方园林</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_3.gif" alt="西方园林" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>西方园林</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_4.gif" alt="模块化科幻场景" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>模块化科幻场景</figcaption>
  </figure>
</div>

### 野外场景

不规则地形和变化的光照条件模拟了不可预测条件下的户外跟踪。

<div class="uz-avt-grid" data-category="wilds">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_1.gif" alt="沙漠地图" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>沙漠地图</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_2.gif" alt="希腊岛屿" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>希腊岛屿</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_3.gif" alt="EF Gus 场景" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>EF Gus 场景</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_4.gif" alt="雪地地图" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>雪地地图</figcaption>
  </figure>
</div>

### 现代场景

这些高保真场景代表真实世界环境，如工厂和停车场，要求 agent 适应细节丰富且密集的周围环境。

<div class="uz-avt-grid" data-category="modern">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_1.gif" alt="工业区" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>工业区</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_2.gif" alt="西部城区" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>西部城区</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_3.gif" alt="集装箱堆场" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>集装箱堆场</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_4.gif" alt="郊区" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>郊区</figcaption>
  </figure>
</div>
