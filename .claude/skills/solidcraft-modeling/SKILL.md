---
name: solidcraft-modeling
description: Plan, build, edit and validate parametric SolidCraft parts and assemblies from requirements, sketches, native .sc files or STEP references using SolidCraft MCP or CLI.
---

# SolidCraft engineering workflow

1. Capture purpose, critical interfaces, dimensions, tolerances, material and manufacturing method. Reuse supplied information. For product research, search the project Assembly Catalog and offer up to three relevant references with IDs, files and scope. Skip unavailable or ineligible datasets and proceed from the brief.
2. Follow [Modeling workflow](references/Modeling_Workflow.md) and [Modeling standards](references/Modeling_Standards.md). Consult [Design patterns](references/Engineering_Design_Patterns.md) and [Manufacturing](references/Manufacturing_Guidelines.md) for the actual process. Check [source status](references/Reference_Library_Index.json) before relying on examples.
3. Read [SolidCraft commands](references/SolidCraft_Commands.md) and the installed application's modeling guide. For edits preserve the selected entities, revision and original expressions. Use a separate file for experiments.
4. Write measurable acceptance criteria first. Build in named stages, compare expected and observed geometry after each stage, repair and repeat. Follow the [validation checklist](references/Validation_Checklist.md) including parameter changes and restoration.
5. Deliver the editable .sc revision, requested exports, parameter table, reference provenance and measured results. Identify assumptions, failed checks and work still unverified. For previews use solidcraft-preview. For studio images and animation use blender-product-rendering.
