# Blender Reference Index

Choose references for each shot. Open source scenes to study their lights, cameras, and materials. Use published films for composition and movement. Check the author's terms before reusing assets. The destinations below are relative to this folder.

## Installed by local setup

Unless you chose offline setup, look for `textures/Terlenka_2K/terlenka_2k.blend` and its linked maps, `lighting/studio_small_08_2k.exr`, and `models/BoomBox.glb`. Use the weave to study surface detail, the HDRI for studio reflections, and the radio model to test import and lighting. The table also links to the higher-resolution downloads and editable studio scenes.

## Downloadable scenes and assets

| Reference | How to download and store it | Use |
|---|---|---|
| **4rend Bright Daylight** | On the publisher page, click **Download free**, extract the ZIP, and save its Blender file as `source-scenes/4rend_Studio/Bright_Daylight.blend`. The publisher states Blender 4.0+ and permits personal and commercial renders while restricting redistribution of the scene file. [Download and terms](https://4rend.com/free-jewelry-render-studios/blender-bright-studio-render-scene) | Study soft daylight, contact shadows, and reflections. |
| **Nickel 3D Free Product Scenes** | Open the creator's post and download the `Scene_1.blend`, `Scene_2.blend`, or `Scene_3.blend` attachments into `source-scenes/Nickel_3D/`. The post asks for a tag when sharing resulting work. [Download from the creator](https://www.patreon.com/Nickel3D/posts/free-product-96510425) | Compare camera framing and different Cycles light rigs. |
| **Poly Haven Terlenka** | On the asset page, select **4K** and **Blender**, then download and extract into `textures/Terlenka_4K/`. Keep `terlenka_4k.blend` beside its supplied `textures/` subfolder. [Download the material](https://polyhaven.com/a/terlenka) | A fine weave for testing the fabric grille. Set the scale and color for your speaker. |
| **Poly Haven Studio Small 08** | Select **4K** and **EXR**, then save the file to `lighting/studio_small_08_4k.exr`. In Blender, load it as a World Environment Texture. [Download the HDRI](https://polyhaven.com/a/studio_small_08) | Neutral studio reflections for satin plastic and soft highlights on fabric. |
| **Microsoft / Khronos Boom Box** | Download `BoomBox.glb` into `models/`. Use Blender's glTF import. [Download GLB](https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/BoomBox/glTF-Binary/BoomBox.glb) · [Source and license](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/BoomBox) | A portable radio model for testing import and studio lighting. It has no ready-to-render studio scene. |

The two Poly Haven assets and the Khronos model are CC0. Terms for source scenes are provided by their creators. [Poly Haven license](https://polyhaven.com/license)

## Visual references for shots and animation

| Reference | What to study |
|---|---|
| **Orbit, Seha Studio** | Frame the fabric, trim ring, and status light together. Compare close-up and hero lighting. [Case study](https://seha.studio/work/speaker-product-render/) |
| **Honeywell speaker, Uku Lab** | Follow the progression from exterior to cutaway to exploded view. Study how far the parts separate before their relationship stops reading. [Case study and film](https://www.ukulab.com/work/honeywell-speaker/) |
| **Onemarsmedia exploded-view showreel** | Look at separation axes, part order, and reassembly timing across Blender product examples. [Showreel and breakdown](https://onemarsmedia.com/case-study/3d-exploded-view-product-animation/) |
| **Max Kulich headphones** | Study a compact audio assembly and how the arrangement reveals the driver and other internal components. [Making-of and video](https://www.maxkulich.com/post/3d-animation-of-headphones-making-of) |
| **INDEX 3D mechanical switch** | A Blender keyframing and lighting walkthrough. The companion source file has separate access through the creator. [Tutorial](https://www.youtube.com/watch?v=CNEwe6FGQEE) · [Source file page](https://www.patreon.com/index3d/posts/blend-file-view-107390379) |
| **BlendAtlas mechanical switch** | The creator lists an editable Cycles scene for a looping exploded view. Use it to study keyframes and assembly order if you acquire the project. [Creator listing](https://blendatlas.com/products/mechanical-switch-exploded-view-animation-blender-3d) |

For the speaker tutorial, pick **a studio scene for the hero**, **Orbit and Terlenka for the fabric close-up**, and **Honeywell or Onemarsmedia for the exploded animation**. Use your own SolidCraft assembly for the parts in the final shot.
