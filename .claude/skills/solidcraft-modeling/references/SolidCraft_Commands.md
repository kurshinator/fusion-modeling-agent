# SolidCraft command guide

## Select a session

Use the installed build as the command authority. Read the bundled guide via
`skill_reference({"skill":"solidcraft-modeling"})` and request `file: "SKILL.md"`
for its workflow. Read `solidcraft-checking` with `file: "reference/check-loop.md"`.
For CLI work the equivalents are `solidcraft-cli skill solidcraft-modeling`,
`solidcraft-cli skill solidcraft-modeling reference.md` and
`solidcraft-cli skill solidcraft-checking reference/check-loop.md`.

Start MCP with `inspect_design({"measure":false,"sketches":false})` to identify
the design, current selection and existing bodies. A headless server can hold a
different design from the desktop. Never reset an unrelated document. Use
`solidcraft-editing` for existing parts. Save a version and use `edit.checkpoint`
before risky changes. A CLI process operates on saved inputs only.

## Build and inspect

- Use mm and degrees for design expressions, Z up. Confirm sketch axes from the installed guide. Convert source units once. Camera rotations may use radians.
- Use `find_commands` to check IDs and schemas. Run `call_command` with id, params and delta enabled, or group related steps in `batch` with report true and verbose false. State expected changes before execution. If still running, use `pending` to collect the result before proceeding.
- Add named drivers with `parameters.add`. Use expressions such as `plate_length/2 - 5 mm` for dependent positions. A numeric point selects a nearby edge or face. Calculate picks in world coordinates and check the selected geometry.
- Prefer `solid.box`, `solid.cylinder` and `solid.hole` for simple shapes. For custom sections use constrained sketches, dimension to the origin or stable datums, run `sketch.solve` to zero degrees of freedom and verify the profile before extruding.
- Name features and bodies. Round exterior edges before `solid.shell`, then build internal ribs and mounts. Target cuts explicitly, set depth for blind and single-wall holes, and check patterns and mirrors for duplicates.
- Inspect the reported changes. A cut must change the target and a join must connect to it. Diagnose rejected input, timeline failure and unexpected shape separately. Edit with `timeline.edit` or `parameters.change`, or use `edit.restore_checkpoint` before retrying.
- For assemblies read the bundled `solidcraft-mechanisms` guide, ground the reference component and verify joint axes, limits, allowed motion and collisions across travel. For bends read `solidcraft-sheetmetal` and inspect the folded model and flat pattern before DXF export.

## Evidence

Use `measure` for overall bounds, `body_topology` or `inspect.holes` for count,
axes, diameters and position, `inspect.thickness` for walls and
`inspect.interference` for overlaps. Measure positive clearance separately.
Record target, observed value, units and status per check. Evaluate mass only for a
specified budget with confirmed materials and capacity only for a container.

Record original expressions. Test changed drivers in a batch with
`coalesce_parameters: true`, measure again, restore the original expressions
in a second batch and recheck before saving. If restoration fails, recover the
checkpoint and keep the original file intact. Use .sc for editable history,
STEP for solids and OBJ for Blender. Check units, orientation and body counts
after exchange. An imported STEP body has no proven source parameter history.

## Standalone CLI example

Save this array as plate.json. Expect one closed 60 × 40 × 4 mm body.

```json
[
  {"command":"parameters.add","params":{"name":"plate_length","expression":"60 mm"}},
  {"command":"solid.box","params":{"name":"Base plate","body_name":"Plate","operation":"new","length":"plate_length","width":"40 mm","height":"4 mm","corner":[0,0,0]}}
]
```

```sh
solidcraft-cli run plate.json --param-check strict --save plate.sc --out plate.step
solidcraft-cli eval plate.sc --param 'plate_length=75 mm'
solidcraft-cli eval plate.sc
solidcraft-cli eval plate.step
```

The override should change only X to 75 mm for that evaluation. Both subsequent
reads should return the original dimensions. In the project use
`python3 tools/check_solidcraft.py` for an isolated test.
