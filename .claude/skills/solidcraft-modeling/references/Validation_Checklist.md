# Validation Checklist

Use `PASS`, `FAIL`, `NOT_RUN`, or `N/A` with a reason. A pass needs evidence against a defined criterion. Record model revision, SolidCraft build, execution route, parameter expressions and test set, source revision, measuring method and result units. Treat required failed or unverified checks as open at the requested gate.

| ID | Check | Evidence |
|---|---|---|
| V01 | Model scope and provenance | Correct file, components and occurrences, intended design mode, input revisions, open assumptions and expected exports. |
| V02 | Constraints and references | Driving sketches solved with zero degrees of freedom. Confirm intended closed profiles, active expressions, and legitimate external references. |
| V03 | Recompute and timeline | Recompute and inspect feature health and diagnostics. Compare component, body and key feature counts against expected values. Resolve or document each warning. |
| V04 | Geometry integrity | Intended solids confirmed, required volumes positive, no unexplained disconnected pieces. Use section views to inspect shell, local wall sections, joins, small features and cut extents. If using surfaces, check intended boundaries and continuity at controlled transitions. |
| V05 | Nominal dimensions | Measure critical dimensions from agreed datums, including hole layouts, wall sections and mating envelopes. Compare to controlled model intent using explicit units. |
| V06 | Parameter robustness | Test nominal, minimum, maximum and selected interacting extremes from valid ranges. Compare dimensions, body counts, feature health, fit and naming after each change. If invalid input is exercised, use a scratch copy and verify that it is rejected or clearly diagnosed. Restore expressions and verify the original state. |
| V07 | Interference and clearance | Check all relevant occurrence pairs in assembly coordinates. Document intended threads, press fits or contact separately. Measure minimum positive gaps and tolerance effects, then inspect motion at end stops and across the travel. |
| V08 | Assembly and service | Check insertion sequence, cable envelope, access for drivers and installation tooling, pack-out placeholders if required, and service removal. |
| V09 | Manufacturing and inspection | Review process-specific features from [Manufacturing Guidelines](Manufacturing_Guidelines.md). Record supplier/material capability, approved tolerances, and inspection method for critical features. |
| V10 | Physical performance | Compare structural, thermal, acoustic, sealing or durability evidence with required test conditions. Record assumptions, load cases, material data, and any prototype test or simulation results. |
| V11 | Export and reopen | Reopen the native deliverable or verify linked assembly dependencies. Reimport the exchange file when needed and confirm units, geometry and expected coverage. Review drawings against the released model. |

For parametric rebuilds, verify that the final design has no reference meshes or imported bodies substituting for requested editable features. Flex outer-form drivers and overall size, then verify recompute and internal fit. Measure and report shell deviation against the freeform reference where one was supplied. Record any explicitly requested shape-only exception.

## Evidence record for each check

| Field | Record |
|---|---|
| Check and scenario | V-ID, model revision, parameter case or pose |
| Criterion | Expected result or allowable band, units, controlled source |
| Result | Observed value or diagnostics, method, artifact/log/location |
| Status and action | Status, disposition, owner for open issues |

Finish with the validated scope, cases tested, unresolved issues, and release decision. CAD measurements establish geometry under the sampled settings. Manufacturing and physical performance require their own evidence.
