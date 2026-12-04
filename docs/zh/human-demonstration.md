# 人类演示

> 下方按键对应原始**专用人工演示二进制**及其视频，不适用于所有当前包或 Python 键盘示例。已核对的当前脚本路径及 `I/J/K/L`、`F/H/E` 按键见[用户指南](user-guide.md)。是否支持游戏内直接切换控制对象，取决于实际包的 Blueprint。

为确保更流畅、更直观的用户体验，我们开发了一个额外的视频游戏风格二进制程序。用户可通过简单的数字键在不同 agent 类型之间无缝切换，并使用键盘和鼠标控制其移动与视角。这消除了对第三方键盘映射库（如 pynupt.keyboard）的依赖。该方法提供了更灵活、动态且逼真的第一人称视角，帮助研究人员实现高质量的具身智能数据采集。


## 键盘控制说明：

1. 启动环境后，您将进入观察者模式，可使用虚拟相机自由探索。
1. 准备切换？按键盘上的“1”至“4”键，可在控制人类、汽车、摩托车和无人机之间切换。
1. 使用“W、A、S、D”向任意方向移动。
1. 使用“E”从地面或桌面上拾取物品。
1. 驾驶无人机？按“E”升高，“C”降低，并使用鼠标旋转视角。
游戏开始！


## 示例

我们展示了一些由人类控制器采集的不同身体形态的示例视频。

<div class="uz-media-grid" data-columns="4">
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls playsinline preload="metadata" width="1280" height="720" src="../../assets/human_humanDemonstration.mp4"></video>
    </div>
    <figcaption>人类</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls playsinline preload="metadata" width="1280" height="720" src="../../assets/Car_humanDemonstration.mp4"></video>
    </div>
    <figcaption>汽车</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls playsinline preload="metadata" width="1280" height="720" src="../../assets/Drone_humanDemonstration.mp4"></video>
    </div>
    <figcaption>无人机</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls playsinline preload="metadata" width="1280" height="720" src="../../assets/MotorBike_humanDemonstration.mp4"></video>
    </div>
    <figcaption>摩托车</figcaption>
  </figure>
  <figure class="uz-media-card">
    <div class="uz-media-frame">
      <video controls playsinline preload="metadata" width="1280" height="720" src="../../assets/Robot_humanDemonstration.mp4"></video>
    </div>
    <figcaption>机器人</figcaption>
  </figure>
</div>