# SolidCraft Modeling & Engineering Agent

Turn a dimensioned brief, sketch or STEP reference into an editable SolidCraft
design with Codex or Claude Code. The project includes CAD instructions, an
optional STEP reference catalog, a local test model and Blender rendering tools.

## Setup

Open this checkout as the project root. Install SolidCraft and Python 3.9 or newer.
Run the following commands from the repository root.

```sh
python3 tools/setup_project.py --offline
python3 tools/check_solidcraft.py
```

The check uses temporary files. It builds a 60 × 40 × 4 mm plate, varies its
length to 75 mm, verifies the saved baseline, reopens STEP and checks PNG output.
The launcher uses SOLIDCRAFT_CLI if set, then PATH and the macOS app bundle.
To select another installation set SOLIDCRAFT_CLI to the full executable path.

- **Codex** reads [AGENTS.md](AGENTS.md). Use your existing SolidCraft MCP connection. Without one, the project can still build saved designs through the CLI below.
- **Claude Code** reads [CLAUDE.md](CLAUDE.md) and can start the [project MCP server](.mcp.json) over stdio. Approve the project connection in your client. The launcher grants this server access to the project’s local-data folder.
- **Other MCP clients** can launch Python 3 with the absolute path to tools/solidcraft_cli.py followed by the argument `mcp`. Use a local session with file access for execution.

For live edits open the intended design in SolidCraft before connecting.
Ask the agent to read the current document with `inspect_design` and confirm
the revision. A headless session can be empty even when a design is open elsewhere.

## Try a design

> Make an editable 60 × 40 × 4 mm mounting plate. Add four 3.2 mm through holes,
> each 5 mm from its two nearest edges. Test that the edge offsets stay fixed
> when the length increases to 75 mm. Restore 60 mm and deliver .sc and STEP.

The [minimal example](examples/plate.json) demonstrates the base plate alone.
Use a fresh output name if you already have files at these paths.

```sh
python3 tools/solidcraft_cli.py run examples/plate.json --param-check strict --save local-data/plate.sc --out local-data/plate.step
python3 tools/solidcraft_cli.py eval local-data/plate.sc --param 'plate_length=75 mm'
python3 tools/solidcraft_cli.py snapshot local-data/plate.sc --out local-data/plate.png --no-grid --no-axes
```

The [modeling skill](.claude/skills/solidcraft-modeling/SKILL.md) covers dimensions,
feature dependencies, assemblies, manufacturing and [acceptance checks](.claude/skills/solidcraft-modeling/references/Validation_Checklist.md).
Keep .sc as the editable source. STEP transfers geometry. Inspect imported units and
part placement before using a reference.

## Images and optional assets

Use [SolidCraft preview](.claude/skills/solidcraft-preview/SKILL.md) for viewport
images. For studio images, close-ups or animation export OBJ with
`python3 tools/solidcraft_cli.py run local-data/plate.sc --out local-data/plate.obj`
and follow the [Blender skill](.claude/skills/blender-product-rendering/SKILL.md).
Running `python3 tools/setup_project.py` without --offline downloads the starter
assets when Blender is available. See the [Blender index](02_Blender_References/Blender_Reference_Index.md).

Search the optional [assembly catalog](catalog/Assembly_Catalog.md) with
`python3 tools/assembly_catalog.py search speaker`. The external Gallery dataset
is restricted to non-commercial research. For commercial work choose your own
or appropriately licensed references. See [downloads and terms](Reference_Downloads.md).

## Portable skills

Download [modeling](solidcraft-modeling-skill.zip), [preview](solidcraft-preview-skill.zip)
or [Blender](blender-product-rendering-skill.zip) for clients that accept skill ZIPs.
Rebuild a package with `python3 tools/package_skill.py solidcraft-modeling`,
substituting the skill directory name as needed. The checkout includes the
launcher, example and catalog separately.

Adapted from mattward5500’s modeling agent under the [MIT license](LICENSE).
