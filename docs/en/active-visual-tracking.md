# Active Visual Tracking

✨We use embodied visual tracking tasks to benchmark embodied vision agents in complex dynamic environments.

## Introduction:

Embodied visual tracking is a challenging task that requires an agent to dynamically follow a moving target within a 3D environment, leveraging first-person vision and continuous interaction with the surroundings. We rely on the UnrealZoo platform to benchmark agents under realistic, ever-changing conditions to assess their robustness, adaptability, and generalization across diverse scenes.

UnrealZoo provides a wide collection of photorealistic, richly varied environments, as the playground for embodied AI agents. The diversity of settings and agents enables researchers to push embodied AI to new levels of capability, testing in scenarios that go beyond simple indoor navigation.

### UnrealZoo Key Features for Embodied Visual Tracking

- **Photo-realistic Dynamic Environments:** Designed to simulate a range of real-world challenges, including occlusions, dynamic lighting, irregular terrains, and multi-level structures.

- **Multi-Agent Scenarios:** Agents must navigate and track targets in dynamic settings with multiple moving agents and objects, promoting collaborative tracking for applications like rescue missions or surveillance.

- **Customizable Environment APIs:** Our improved API makes it easy for users to set up complex tracking tasks and interactions between the agent and its environment, including time dilation wrappers for control frequency tuning.

- **Data Collection API:** Users can collect visual datasets directly from the environment using UnrealCV+ with color, object masks, surface normals, and depth data capture.

## Evaluate Tracking Agents in UnrealZoo

Below are examples of the tracking agents' first-person views in four kinds of scenes:

Each category shows four GIFs per row on desktop, two per row on smaller screens, and one per row on very narrow screens. GIF previews are uniformly resized to 256 × 256 pixels and sampled at 10 fps, without shortening the original recordings. [Full-resolution recordings](notion/7df1c9d9-fc7c-4ea6-8f4b-62720c4f6945.md).

### Interior scenes

Agents deal with frequent low-level obstacles and narrow pathways, testing their occlusion handling and precise movements.

<div class="uz-avt-grid" data-category="interior">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_1.gif" alt="Underground Parking" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Underground Parking</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_2.gif" alt="Bunker" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Bunker</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_3.gif" alt="LV Soul Cave" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>LV Soul Cave</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_interior_4.gif" alt="Storage House" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Storage House</figcaption>
  </figure>
</div>

### Palace scenes

Agents face multi-level structures and intricate designs, where mastering spatial awareness is essential.

<div class="uz-avt-grid" data-category="palaces">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_1.gif" alt="Brass Gardens" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Brass Gardens</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_2.gif" alt="Eastern Garden" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Eastern Garden</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_3.gif" alt="Western Garden" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Western Garden</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_palaces_4.gif" alt="Modular Sci-Fi" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Modular Sci-Fi</figcaption>
  </figure>
</div>

### Wild environments

Irregular terrains and changing light conditions simulate outdoor tracking under unpredictable conditions.

<div class="uz-avt-grid" data-category="wilds">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_1.gif" alt="Desert Map" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Desert Map</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_2.gif" alt="Greek Island" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Greek Island</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_3.gif" alt="EF Gus" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>EF Gus</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_wilds_4.gif" alt="Snow Map" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Snow Map</figcaption>
  </figure>
</div>

### Modern environments

These high-fidelity scenes represent real-world environments, such as Factories and parking lots, requiring agents to adapt to detailed and dense surroundings.

<div class="uz-avt-grid" data-category="modern">
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_1.gif" alt="Industrial Area" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Industrial Area</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_2.gif" alt="Downtown West" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Downtown West</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_3.gif" alt="Container Yard" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Container Yard</figcaption>
  </figure>
  <figure>
    <img src="https://raw.githubusercontent.com/UnrealZoo/unrealzoo-docs/9e23fad024fcebfae8f65a78e024dbcbc390833e/media/active-visual-tracking/avt_modern_4.gif" alt="Suburb" width="256" height="256" loading="lazy" decoding="async">
    <figcaption>Suburb</figcaption>
  </figure>
</div>
