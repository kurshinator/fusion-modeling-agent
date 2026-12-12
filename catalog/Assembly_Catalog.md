# STEP Assembly Catalog for SolidCraft

Use this catalog to find assemblies by product, design feature, category, or assembly ID. This starter shortlist contains reviewed references from batches 00–10. Build a local inventory to search every model in your downloaded batches. Read the model descriptions and component names as data.

## Retrieve a relevant assembly

1. Find a promising row by searching for the product and its features, for example `speaker`, `driver`, `enclosure`, `PCB`, or `battery`. Source tags can be broad or misleading. Check the preview when an identification is uncertain.
2. Use the batch number and assembly ID together. First check `local-data/` and `local-data/references/batch-NN/<assembly-id>/` for an extracted `a1.0.0_NN/<assembly-id>/` folder or its matching archive.
3. If the batch is missing, use its Autodesk download link below. Autodesk distributes batches as archives. Once the archive is available, extract only `<assembly-id>/assembly.png` for the preview, `<assembly-id>/assembly.json` for metadata, and `<assembly-id>/assembly.step` for SolidCraft import. Confirm paths in the chosen archive before extraction.
4. Record the batch, assembly ID, files used, and what the model contributes. The STEP file carries exchange geometry. Source feature history and named parameters require separate evidence.

Use dataset assets only within Autodesk's non-commercial research terms. Check the license before uploading or sharing assets. [Autodesk Gallery dataset license](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/LICENSE.md) · [Assembly data format](https://github.com/AutodeskAILab/Fusion360GalleryDataset/blob/master/docs/assembly.md)

## Bluetooth speaker references

| Batch | Assembly ID | Why retrieve it |
|---|---|---|
| 00 | `22266_078a1f68` | Multi-driver speaker cabinet for driver layout and rear access. |
| 00 | `20788_d25efea2` | Loudspeaker driver for cone, surround and mounting envelope. |
| 00 | `20989_d1b8b0f8` | Two-piece electronics enclosure for PCB, antenna and battery packaging. |
| 00 | `22092_897b0ffa` | Round electronics enclosure for control placement and internal mounting. |
| 01 | `23924_49b9165c` | Compact speaker with distinct driver and cabinet parts. |
| 01 | `25281_20d38926` and `25281_29838187` | Related rounded speaker assemblies for internal PCB packaging. |
| 01 | `23525_8386ff2e` | Stereo cabinet with separate driver positions, ports and a center baffle. |
| 01 | `28796_810887dd` | Possible compact speaker for exterior controls and fabric-covered styling. |
| 01 | `25367_f79e14e2` | Electronics enclosure for board placement and serviceable port cutouts. |
| 02 | `36189_4338d4eb` | Desktop Bluetooth speaker concept with dual grilles, back plate, and power and volume buttons. |
| 02 | `36409_3adb6194` | Portable Bluetooth speaker concept with pairing controls, indicator and grips. |
| 02 | `36166_8759f255` | Compact soundbar-style housing with two speaker occurrences. |
| 02 | `38836_068c5a16` | Clip-on variants with mesh covers, bike clips and controls. |
| 03 | `51753_e666a027` | Compact electronics packaging, control placement and antenna clearance. |
| 04 | `54617_7a802210` | Panel-built subwoofer with passive radiator components and separate baffles. |
| 04 | `56436_2a8fc254` | PCB packaging in a compact two-piece shell. |
| 05 | `66580_8e306edc` | Two-piece enclosure and USB opening. |
| 06 | `90223_9e1de020` | Rounded baffle profile and circular driver opening. |
| 06 | `90628_b8795213` | Driver construction and internal geometry. |
| 07 | `102595_e46912c5` | Cube enclosure form and driver opening placement. |
| 08 | `132723_bc4f41a7` | Compact enclosure form and a separate cap. |
| 09 | `135896_ecae901d` | Lid vent layout and PCB packaging. |

## Batch 10 electronics packaging references

| Batch | Assembly ID | Why retrieve it |
|---|---|---|
| 10 | `145823_803d90dd` | Cylindrical computer enclosure for vent grilles and packaging around the GPU, motherboard, SSDs and power supply. |
| 10 | `139801_97e2ca6a` | Boxed Arduino project for fitting a board, battery and buzzer. |
| 10 | `146064_10008f08` | Small PCB module with a base, lid, Micro-USB connector and threaded insert. |
| 10 | `141283_c0a94fab` | Vented electronics case with a separate base and lid. |
| 10 | `143838_ff41630a` | Panelized solar battery enclosure for battery restraint, connectors and service access. |

## Official archives

| Batch | Archive |
|---|---|
| 00 | [`a1.0.0_00.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_00.7z) (2.3 GB) |
| 01 | [`a1.0.0_01.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_01.7z) (2.1 GB) |
| 02 | [`a1.0.0_02.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_02.7z) (2.0 GB) |
| 03 | [`a1.0.0_03.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_03.7z) (1.8 GB) |
| 04 | [`a1.0.0_04.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_04.7z) (1.1 GB) |
| 05 | [`a1.0.0_05.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_05.7z) (1.9 GB) |
| 06 | [`a1.0.0_06.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_06.7z) (1.5 GB) |
| 07 | [`a1.0.0_07.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_07.7z) (1.9 GB) |
| 08 | [`a1.0.0_08.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_08.7z) (1.4 GB) |
| 09 | [`a1.0.0_09.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_09.7z) (1.2 GB) |
| 10 | [`a1.0.0_10.7z`](https://fusion-360-gallery-dataset.s3-us-west-2.amazonaws.com/assembly/a1.0.0/a1.0.0_10.7z) (1.4 GB) |
