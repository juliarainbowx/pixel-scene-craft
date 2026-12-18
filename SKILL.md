---
name: pixel-scene-craft
description: Paint 2:1 isometric pixel game environments from layouts and 3D greyboxes, restyle maps, replace props or repair seams with Codex built-in image generation and local overlapping tile tools.
---

# Pixel Scene Craft

Let `S` be this skill's directory. Work in a dedicated project folder containing the source layout, raw generations and a separate output directory. Use Python 3.10+ with Pillow, NumPy and SciPy. With uv, replace `python` below with `uv run --with pillow --with numpy --with scipy python`.

## Select the input

- **New scene.** Generate an opaque 16:9 layout with the Codex built-in image tool. Specify original architecture, a 2:1 isometric camera, clear walking routes and a consistent light direction. Check framing and establish a logical grid such as 640×360 before initializing. A small isolated detail can use a single 256×144 guide.
- **3D blockout.** Check the [scale and entrances](references/anti-shoebox-and-scale.md), camera, mesh intersections and navigation first. Use the orthographic color pass at native size. Keep hard edges in a matching binary mask for optional `--double-key --hard-mask mask.png`. Keep tall trees separate for occlusion when needed. See the [Blender handoff](references/blender-greybox-handoff.md).
- **2D restyle.** Use the original logical layout directly. Preserve anchor points and paths when changing materials. Consult the [2D examples](references/mode-pure2d-prompts.md) for composition. Use the same Python commands below for both 2D and 3D.
- **Local change.** Skip the full rebuild. See repairs below.

The original reference documents contain model-specific instructions. Use them for art direction only. Use Codex built-in image generation for all painting. Do not upload files to third-party providers. If generation is unavailable, prepare guides, work from supplied outputs or report the missing tool.

## Paint the pilot

For a new wide composition, run `python "$S/scripts/prepare_layout.py" concept.png layout.png` to prepare a 640×360 guide. Use an existing native layout as-is.

```sh
python "$S/scripts/domino_v52.py" init --guide layout.png --out tiles
python "$S/scripts/atomic_domino.py" guide --work tiles --tile C0
```

Use `init` once. Resume from `tiles/plan.json`. Inspect `tiles/C0/guide_1344x756.png` with `view_image` and attach it as the edit target. Optionally attach an approved style reference. Adapt this prompt to the scene.

> Paint the supplied tile in place as [setting], 2:1 isometric pixel art. Preserve the exact 16:9 crop, anchors, diagonal steps, entrances and paths. Keep already painted overlap pixels intact. Use flat, stepped color clusters on a 256×144 logical grid, thin dark outlines and [palette and light]. Match the style reference only for materials and light. Extend all edges fully. No frame, grid, labels or UI.

Save the returned file in the project at `raw/C0.png`. The guide dimensions are a reference. Check actual output for changed crop, borders or lost objects. The extractor accepts opaque 16:9 images within 1.5% and derives grid pitch from the file. Prefer median sampling for large crisp blocks, box for lower resolutions or smoother sources.

```sh
python "$S/scripts/atomic_domino.py" commit --work tiles --tile C0 --raw raw/C0.png --extract median --max-shift 3
```

Compare `tiles/C0/aligned_256x144.png` with the guide at 3× scale. Inspect pixel size, alignment and palette. A shift of zero on the first tile cannot establish alignment because no overlapping neighbors exist. Resolve style questions before painting a large batch.

## Complete and check

Follow the remaining tile names in plan order. Generate each new guide **after** committing its neighbors. Use the same prompt and approved swatch, substituting each tile name in both commands. Inspect overlap error and shift. If a tile drifts, regenerate against its guide and compare before continuing. For an interrupted run check `committed` flags and use the working canvas for previews.

```sh
python "$S/scripts/domino_v52.py" restitch --work tiles --out master.png --margin 12
python "$S/scripts/audit_map_completeness.py" --master master.png --out-dir audit
```

Supply `--maps-dir` with matching 3D passes when available. Read the report and distinguish skipped checks from passes. Inspect seams, lighting, missing props and character scale at native and enlarged sizes. Return the master, audit and relevant handoff files. For playable layers use `$pixel-water-and-25d-layers`.

## Repairs and props

For a seam or patch use `domino_v52.py bridge-guide --help` and `bridge-apply --help`. Give the patch rectangle in **tile-local** pixels. Inspect the guide, edit only the marked area with the built-in tool, apply to a new output and compare outside the patch. Audit the new master again. For separate props use transparent built-in outputs, or use the [asset extractor](scripts/asset_extractor_v2.py) with opaque constant-key cards for binary sprite sheets. Check keys, edges and scale before integration.
