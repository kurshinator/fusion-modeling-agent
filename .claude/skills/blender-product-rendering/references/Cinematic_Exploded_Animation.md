# Cinematic exploded animation

Use this option for Blender product videos, including cinematic exploded sequences, assembly sequences, and camera walkthroughs. Retain the still-render workflow for look development and use the already approved materials and studio rig where applicable. SolidCraft remains the source of part dimensions and assembly placement.

## Stage the model and action

- Read the local Blender Reference Index. Use Honeywell for the sequence of product reveal, cutaway, and exploded composition. Use the studio and speaker examples for lighting and material detail. Identify what is actually modeled before promising a reveal.
- Save an editable animation copy with distinct, named component groups. Record or preserve the assembled pose at the first frame. Parent moving groups to suitable controls while keeping their assembled world transforms. Avoid shared transform edits that also move the original scene. Keep the main chassis fixed unless the shot calls for moving the whole product.
- Plan each beat with time range, camera, focal point, moving group, axis or pivot, and clearance assumptions. Keyframe start and end poses with controlled ease-in and ease-out. Check intermediate frames for overshoot, intersections, detached fasteners, clipped geometry, and hierarchy errors. Stage conceptual separation only when clearly labeled as illustrative. Validate service paths separately when the video claims to demonstrate them.
- Give each action room to read. Hold the camera steady during the busiest motion, then use a modest orbit to reveal mounting details. Use selective depth of field for the opening detail and enough depth of field to read the complete exploded assembly. Check that motion blur preserves the visibility of small hardware.

For an assembly video, set the opening pose to exploded and keyframe the actual installation order. Recheck part paths and camera timing if reversing a disassembly. For a camera walkthrough, keep the product assembled and animate the view and focus across the requested features.

## Proposed first speaker cut

Use 24 fps and 240 frames for a 10-second sequence if no runtime is requested.

| Time | Shot |
|---|---|
| 0–2 s | Open on fabric, trim, and status lights, then reveal the assembled silhouette. |
| 2–4 s | Move to a three-quarter view with room for the explosion and hold the chassis steady. |
| 4–7 s | Stagger cover, grille and internal group moves where present. Follow actual removal axes where known. |
| 7–10 s | Hold the exploded composition with a slight orbit if it reveals a useful interface. |

For a loop, add reassembly time or shorten another beat. Match the opening and closing poses, camera, lighting, and velocity at the cut. Use a neutral studio pass before adding dramatic lighting, focus shifts or blur.

## Preview, render and deliver

1. Review a low-resolution playblast or preview sequence plus stills at the assembled, mid-motion, and exploded frames. Check part legibility, light continuity and the camera crop. Correct the keyframes and ease before committing to a final frame range.
2. Save the approved scene. Render numbered images to a fresh directory. This makes failed or missing frames recoverable without rerendering the whole clip. Use PNG for normal delivery or OpenEXR if linear compositing is requested. Example for frames 1–240:

       blender -b --disable-autoexec speaker_exploded.blend -S Exploded -s 1 -e 240 -o //frames/frame_#### -F PNG -x 1 -a

3. Check frame numbering, count, image dimensions and key frames. Fill gaps with the original scene and settings. Encode only the intended contiguous sequence at the scene's effective frame rate. For 1920 × 1080 opaque PNGs at 24 fps, one option is:

       ffmpeg -n -framerate 24 -start_number 1 -i frames/frame_%04d.png -frames:v 240 -c:v libx264 -pix_fmt yuv420p -movflags +faststart speaker_exploded.mp4

   Use FFmpeg when available or encode the checked sequence in Blender's Video Sequencer. If no verified encoder is available, deliver the frames and report video encoding pending. If Blender cannot execute, deliver a timed shot plan and mark rendering pending.
4. Play the exported video. Verify duration, frame rate, crop, final hold, and looping seam where requested. Deliver the editable animation scene, MP4 when encoded, and key stills or the retained frame sequence when useful. Record model revision, shot timing, references and visual assumptions.

[Blender animation rendering](https://docs.blender.org/manual/en/latest/advanced/command_line/render.html) · [FFmpeg image sequences](https://ffmpeg.org/ffmpeg-formats.html#image2-1)
