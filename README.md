# Pixel Scene Craft for Codex

Adapted from [cayden970207/nb3-pixel-scene-craft](https://github.com/cayden970207/nb3-pixel-scene-craft), part of [Pixel Barista](https://github.com/cayden970207/pixel-barista). The upstream [license](LICENSE) and history are preserved.

Use the Codex image tool to paint overlapping isometric tiles from a 2D layout or a 3D blockout. The local tools check the returned crop and opacity, sample the actual image dimensions and stitch complete maps. A partial run can be resumed. This fork removes the external image upload client.

Use Python 3.10+ with Pillow, NumPy and SciPy, or uv. Run `python -m unittest discover -s tests` to check extraction, alignment, coverage and map auditing. The original [visual comparison](samples/scene_greybox_to_pixel.png) and prompt references come from upstream. They illustrate the technique, not a quality guarantee for new generations.

## Install in Codex

Ask Codex to run the following request.

> Use $skill-installer to install the repository root of https://github.com/juliarainbowx/pixel-scene-craft as `pixel-scene-craft` (path `.`, explicit name `pixel-scene-craft`).

## Try it

> Use $pixel-scene-craft to turn my attached isometric layout into a rainy bookshop street. Paint the center tile first and show the 3× preview.

See [SKILL.md](SKILL.md) for the workflow and commands. The image tool runs inside Codex. The local scripts need no image provider keys.

## Related Codex skills

[pixel-character-craft](https://github.com/juliarainbowx/pixel-character-craft) · [pixel-water-and-25d-layers](https://github.com/juliarainbowx/pixel-water-and-25d-layers)
