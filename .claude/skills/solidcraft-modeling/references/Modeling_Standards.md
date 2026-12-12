# Modeling Standards

Build editable mechanical and product designs in SolidCraft. Start with [Modeling Workflow](Modeling_Workflow.md) and use [Validation Checklist](Validation_Checklist.md) as the acceptance gate.

## Evidence and decisions

| Status | Meaning |
|---|---|
| Required | Explicit user requirement, approved drawing, or applicable contractual requirement. Record its source and revision. |
| Verified reference | Primary documentation was inspected. Record its scope. A verified source does not establish that its guidance applies to a particular part. |
| Proposed default | Reversible project convention or preliminary value. Record rationale and acceptance status. |
| Unverified | Candidate reference, inferred detail, unresolved input, or capability not demonstrated in the target environment. |

Raise conflicts among controlled requirements before modeling the affected interface. Maintain an assumption log with the affected feature, tentative value and units, evidence, impact, and the decision needed. Leave a critical unknown open at release.

## Proposed project conventions

- Present dimensions in mm and angles in degrees unless the project uses another convention. Supply explicit units at input and normalize on conversion. See [SolidCraft commands](SolidCraft_Commands.md).
- Use a parametric design with captured history. Give each independently manufactured, purchased, or moving part its own component. Name occurrences by role when the same component is placed more than once.
- Put the origin on a stable functional datum or symmetry center. Establish the assembly reference frame and insertion direction first. Prefer origin planes, construction geometry, and controlled interface sketches for primary references.
- Name user parameters by function in lower snake case, such as `pcb_mount_pitch_x`, `tray_wall`, and `lid_gap_per_side`. Store units, purpose, source, and valid range. Use equations for derived values. Define whether each gap is per side, total, axial, or diametral.
- Use descriptive names such as `PCB Mount Layout` or `Connector Cutout`. Keep dimensions for the same design intent under a common driver. Record deliberate cross-component links and keep them one-way.
- Use sketches scoped to a purpose. Constrain geometry with meaningful relations, then dimension the remaining degrees of freedom. Finish each sketch with `sketch.solve` reporting zero degrees of freedom. Express motion through joints. Use driven dimensions for inspection. Limit fixed geometry to intentional immutable references.
- Sequence the timeline by dependency: datums and layout, primary forms, interfaces and attachments, secondary cuts and patterns, then cosmetic finishing. Place shape-defining blends where the design needs them. Before using a generated face or edge upstream of critical features, assess whether it survives the intended parameter range.
- Preserve freeform source geometry as a reference when original inputs define the appearance. Document which sections, silhouettes, surfaces, and interfaces are controlled. Rebuild all final geometry, including the exterior shell, with parameter-driven features. If parametric reconstruction is blocked, stop and explain the blocker. Retain non-parametric final geometry only for an explicitly requested quick freeform or shape-only model. Record the editable scope.
- Preserve the original design and stage changes in a separate document or controlled version. Record the revision, major parameter changes, linked assets, and any intentionally broken links.
