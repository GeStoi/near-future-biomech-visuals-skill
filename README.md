# Near-Future Biomech Visuals Skill

An AI-agent skill for designing academic visuals, slide systems, research diagrams, dashboards, and motion concepts for biomechanics, digital human motion simulation, wearable robotics, lower-limb exoskeletons, soft exosuits, rehabilitation engineering, and biomedical frontier-technology presentations.

The visual direction is restrained medical-industrial near-future design: dense but legible layouts, clinical contrast, modular panels, precise labels, industrial annotation, controlled motion, and original abstract interface grammar.

## Commercial/IP Audit

This public package has been sanitized for redistribution:

- No commercial game assets are bundled.
- No character art, official logos, faction marks, UI screenshots, or exact poster compositions are bundled.
- High-risk local reference-board images were excluded from the public release.
- References describe abstract, transferable design principles rather than instructions to imitate a named franchise.
- The skill explicitly instructs agents not to reproduce protected works or generate assets in the exact style of a named commercial property.

This is not legal advice. Before using outputs commercially, review the generated work for trademarks, copyrighted source material, and resemblance to protected commercial designs.

## Contents

```text
near-future-biomech-visuals/
  SKILL.md
  agents/openai.yaml
  assets/palettes.json
  references/
  scripts/palette_check.py
```

## Installation

Copy the `near-future-biomech-visuals` folder into your Codex skills directory:

```powershell
Copy-Item -Recurse .\near-future-biomech-visuals "$env:USERPROFILE\.codex\skills\near-future-biomech-visuals"
```

Then start a new Codex session. The skill should trigger when an agent is asked to create or redesign academic research visuals for biomechanics, exoskeletons, wearable robotics, digital human simulation, rehabilitation engineering, or biomedical technology.

## Usage

Example prompts:

- "Apply the near-future biomechanics visual system to this research report."
- "Redesign this slide deck as a clinical-industrial exoskeleton research presentation."
- "Create a paper figure style guide for a digital human motion simulation paper."
- "Generate motion and interaction directions for a wearable robotics dashboard."

## Design Standard

Outputs should remain credible research artifacts first and stylized interfaces second. Preserve axes, units, legends, uncertainty, captions, citations, and scientific readability before adding visual language.

## License

No third-party visual assets are included. The skill instructions, reference text, palette data, and scripts in this repository are released for reuse under the MIT License unless a future `LICENSE` file states otherwise.
