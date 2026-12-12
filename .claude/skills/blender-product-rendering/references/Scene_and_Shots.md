# Scene and shot recipes

## Import checks

Open an existing Blender file or import GLB/glTF if it preserves assembly structure. For SolidCraft OBJ exports, preserve each part's name and confirm how its transform is carried over. Per-part exports need a shared assembly coordinate frame or a placement map. Measure a known dimension and verify orientation, hierarchy, normals, and seams. Re-export finer mesh geometry if curves facet at the intended close-up distance. Preserve the SolidCraft model as the engineering source.

Apply one material per finish where practical. Use Principled BSDF, color data for base color, and Non-Color for roughness and normal maps. Start with subtle normal or bump for weave. Check physical texture scale against a known dimension. Use material overrides in the working render scene and record proposed finishes.

[Blender OBJ](https://docs.blender.org/manual/en/5.0/files/import_export/obj.html) · [Blender Principled BSDF](https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html)

| Shot | Setup | Review |
|---|---|---|
| Studio hero | Use a soft studio environment or broad area key. Add fill or rim where needed. Use a three-quarter view that shows the main functional features and a subtle contact shadow. | Check silhouette, crop, blocked shadows, and clipped highlights. |
| Texture macro | Frame a finish transition, seam, or feature. Use grazing light to reveal surface relief and keep enough depth of field for the relevant surfaces. | At 100%, check weave scale, tiling, moiré, excessive bump, and denoising that erases detail. |
| Exploded still | Duplicate into a separate file or a scene with independent object transforms. Anchor the chassis and move actual named parts along their intended removal directions. Keep enough space for every part to read. | Compare with the assembled source. Check for missing parts, overlap, poor alignment, and clipped geometry. Document illustrative spacing separately from engineered clearances. |

## Speaker example

Study 4rend Bright Daylight or Nickel 3D for lighting, Poly Haven Terlenka for a test weave, and Studio Small 08 for soft reflections. Use Orbit to frame fabric, trim, and status lights together. Use Honeywell as a composition reference for an exploded view of the actual speaker parts. Keep the same camera and lighting when comparing finish variants. [Orbit](https://seha.studio/work/speaker-product-render/) · [Honeywell](https://uku-lab.com/work/honeywell-speaker/)
