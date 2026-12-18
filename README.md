# Social Post Polish

A design and quality-control skill for AI assistants. It helps create, adapt and review social media graphics with rules that work in Canva, Figma, HTML/CSS, image generators and other editors.

## What it covers

- Intentional line breaks, type hierarchy and mobile readability.
- Consistent margins, safe zones, crops and layouts.
- Adaptations for Instagram, Facebook, LinkedIn and other formats.
- Review of a full carousel sequence and its exported files.
- Checks on data, spelling, contrast and each brand's visual identity.

It uses reference measurements and official sources. It doesn't impose a single look and doesn't replace human review.

## Installation

With a compatible Agent Skills manager:

```bash
npx skills add AndresCalvet/social-post-polish --skill social-post-polish
```

You can also copy the [`skills/social-post-polish`](skills/social-post-polish) folder into your assistant's skills directory, following that environment's install instructions.

## How to use it

- Design a four-slide carousel using this brand's visual identity.
- Review these exports and suggest specific fixes for each slide.
- Adapt this post into a story without losing readability or cropping key information.

The skill guides both the design stage and the check of the final export. Brand and project requirements take priority over the general reference values.

## Optional image check

The script needs Python and Pillow in your environment. It checks the dimensions of raster files and creates a mobile preview plus a preview with the selected format's guides.

```bash
python skills/social-post-polish/scripts/check_export.py slide-01.png slide-02.png --format feed-45 --preview-dir review
```

The guides simulate crops or margins; they don't detect text, typos or visual quality automatically. The script never modifies the original images.

## Documentation

- [Skill](skills/social-post-polish/SKILL.md)
- [Formats and official sources](skills/social-post-polish/references/formats-and-sources.md)
- [Examples and review criteria](skills/social-post-polish/references/examples.md)

## License

MIT. Created by Andrés Calvet. Improvements and adaptations are welcome through issues or pull requests. A Spanish version is available at [prolijidad-piezas-redes](https://github.com/AndresCalvet/prolijidad-piezas-redes).
