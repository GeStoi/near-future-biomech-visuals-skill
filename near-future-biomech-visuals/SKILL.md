---
name: near-future-biomech-visuals
description: Create academic research visuals, slides, diagrams, dashboards, image prompts, and motion concepts using a near-future medical-industrial tactical sci-fi design language for biomechanics, digital human motion simulation, lower-limb exoskeletons, soft exosuits, wearable robotics, rehabilitation engineering, and biomedical frontier-technology presentations. Use when Codex needs to turn research content, engineering systems, or scientific data into restrained, high-density, clinical, industrial, stylized visual communication.
---

# Near-Future Biomech Visuals

Use this skill to transform biomechanics, digital human simulation, wearable robotics, exoskeletons, and soft exosuit research into a coherent academic visual system with medical-industrial near-future character.

Do not copy commercial game assets, character designs, logos, faction symbols, UI screenshots, or exact interface layouts. Extract transferable visual principles and produce original academic visuals.

## Workflow

1. Identify the research object: model, simulation, device, experiment, result, system architecture, clinical workflow, or design concept.
2. Choose the output type: slide, research figure, poster, dashboard, web prototype, animation storyboard, image prompt, or visual system.
3. Load only the needed reference files:
   - Style extraction from supplied materials: `references/material-ingestion.md`
   - Core visual language: `references/visual-language.md`
   - Typography, layout, and information hierarchy: `references/typography-layout.md`
   - Color, surface, and material rules: `references/color-materials.md`
   - Motion and interaction rules: `references/motion-system.md`
   - Research figure patterns: `references/research-figure-patterns.md`
   - Slide patterns: `references/slide-patterns.md`
   - Abstracted style rules from locally supplied visual references: `references/asset-derived-style.md`
   - Icon and symbol grammar: `references/icon-system.md`
   - Livestream interface layout grammar: `references/livestream-interface-system.md`
   - Font selection and pairing: `references/font-system.md`
   - Avoid list and IP boundaries: `references/avoid-list.md`
4. Preserve scientific readability before adding stylization. Keep axes, units, legends, uncertainty, labels, and citations legible.
5. Use `assets/palettes.json` for color seeds. Run `scripts/palette_check.py` when checking generated palettes or CSS-like color lists.

## Material Intake

When the user provides real art references, screenshots, posters, motion clips, project files, or engineering assets, treat them as source material for analysis. First classify each item as:

- Raw reference: use only to observe style, composition, density, motion, and color behavior.
- Research asset: preserve as scientific content, such as CAD, plots, photos, diagrams, or simulation frames.
- Candidate permanent asset: include only if it is original, licensed, user-owned, or generated specifically for this skill.

Create permanent skill references from abstracted findings: visual tokens, layout rules, color palettes, motion grammar, diagram components, and original generated reference boards. Do not store unlicensed commercial images as bundled assets.

## Local Reference Boards

No commercial screenshots, franchise marks, character images, logos, or UI captures are bundled with the public version of this skill.

## Output Standard

Every output should feel like a credible doctoral research artifact first and a stylized near-future interface second. Favor restrained density, precise labels, modular grids, clinical contrast, industrial annotation, and controlled motion over decorative effects.
