# UnrealZoo

<div class="uz-lead" markdown>
Photo-realistic virtual worlds for embodied AI research — from first observations to interactive, heterogeneous multi-agent experiments.
</div>

<div class="uz-actions" markdown>
[Get started](getting-started.md){ .md-button .md-button--primary }
[Explore scenes](scene-gallery.md){ .md-button }
[Check compatibility](version-compatibility.md){ .md-button }
</div>

UnrealZoo is a rich collection of photo-realistic 3D virtual worlds built on Unreal Engine, designed to reflect the complexity and variability of open worlds. Playable entities include human characters, robots, vehicles, and animals.

Integrated with [UnrealCV](https://unrealcv.org/), UnrealZoo provides Python APIs and tools for data annotation and collection, environment augmentation, distributed training, and benchmarking agents. These docs cover UnrealZoo and UnrealZoo+ capabilities; consult the [version compatibility guide](version-compatibility.md) before choosing an environment package.

<div class="uz-overview" markdown>
![Overview of UnrealZoo virtual worlds and embodied AI capabilities](assets/overview.png)
</div>

!!! note "Which component do I need?"
    **[UnrealCV+](unrealcv.md)** connects Python to an Unreal Engine environment. **[unrealzoo-gym](gym-interface.md)** is the OpenAI Gym-compatible interface for high-level agent–environment interaction. This site documents both; the simulation code lives in the [unrealzoo-gym repository](https://github.com/UnrealZoo/unrealzoo-gym).

## Start with a working environment

1. **Choose a package.** Check [engine and package compatibility](version-compatibility.md), then follow [Getting Started](getting-started.md) for installation.
2. **Verify interaction.** Use the [User Guide](user-guide.md) for baseline and keyboard-control examples. Confirm your binary path and environment ID before adapting a task.
3. **Design your experiment.** Browse the [scene gallery](scene-gallery.md), [playable entities](playable-entities.md), and [Gym interface](gym-interface.md) to select the world, agent, and observations.

## Choose your workflow

<div class="uz-workflows" markdown>

<section class="uz-workflow" markdown>
### Multi-agent coordination & tracking
Study heterogeneous teams and target-following behavior.

[Task examples in the User Guide](user-guide.md) · [Active visual tracking](active-visual-tracking.md)

**Runtime:** baseline examples launch the binary automatically.
</section>

<section class="uz-workflow" markdown>
### Interactive navigation
Explore keyboard control, navigation, and agent–world interaction.

[Navigation examples in the User Guide](user-guide.md) · [Navigation system](navigation-system.md)

**Runtime:** keyboard examples launch the binary automatically.
</section>

<section class="uz-workflow" markdown>
### RGB-D, LiDAR & occupancy perception
Connect to the environment and choose the observations your experiment needs.

[UnrealCV+ APIs](unrealcv.md) · [Perception & customization guide](perception-and-customization.md)

**Runtime:** check package compatibility; launch behavior depends on the example.
</section>

<section class="uz-workflow" markdown>
### MuJoCo robot physics
Explore Go1 and Micro Duck integration alongside Unreal-rendered worlds.

[MuJoCo robot guide](mujoco.md) · [Package compatibility](version-compatibility.md)

**Runtime:** start the binary or Unreal Editor manually for these examples.
</section>

<section class="uz-workflow" markdown>
### VLN & VLM agents
Investigate visual navigation, tracking, and the limitations of real-time model interaction.

[VLM agent demonstrations](vlm-agent.md) · [VLN baseline updates](whats-new.md)

**Runtime:** follow the model-specific setup in the linked resources.
</section>

<section class="uz-workflow" markdown>
### Runtime MCP agents
Connect an MCP-compatible agent for scene inspection and task control.

[Runtime MCP guide](runtime-mcp.md) · [Supported packages](version-compatibility.md)

**Runtime:** connect to an already running environment.
</section>

<section class="uz-workflow" markdown>
### Data collection & annotation
Use the Python interface for images, masks, and environment control; explore human demonstrations.

[UnrealCV+ documentation](unrealcv.md) · [Human demonstration](human-demonstration.md)

**Runtime:** start the binary manually for direct API collection workflows.
</section>

<section class="uz-workflow" markdown>
### Custom worlds & assets
Choose an existing scene or adapt the world to your experiment.

[Scene gallery](scene-gallery.md) · [Import custom assets](import-custom-assets.md) · [Environment naming](environment-naming-convention.md)

**Before you start:** check the scene and engine requirements.
</section>

</div>

## Why UnrealZoo?

| Platform capability | Research value |
|---|---|
| **100+ photo-realistic worlds and heterogeneous agents** | Evaluate embodied systems across urban, natural, architectural, and industrial scenes with humans, robots, vehicles, and animals |
| **Embodied perception** | Combine RGB-D, masks, panorama, LiDAR, and occupancy observations in the same interactive world |
| **Interactive multi-agent environments** | Study navigation, manipulation, vehicle interaction, tracking, and heterogeneous coordination |
| **Runtime extensibility** | Load external 3DGS environments, customize assets and appearances, and reuse existing agents and task APIs |
| **End-to-end agent workflows** | Connect Gym policies, VLN/VLM systems, Runtime MCP agents, and data-collection pipelines |

Capabilities depend on your package and engine version. See [What's New](whats-new.md) for feature context and [Version Compatibility](version-compatibility.md) for package selection.

## Research & reference

[Architecture](unrealzoo-architecture.md) · [Performance metrics](performance-metrics.md) · [Applications](applications.md) · [Changelog](changelog.md) · [Citation](citation.md)
