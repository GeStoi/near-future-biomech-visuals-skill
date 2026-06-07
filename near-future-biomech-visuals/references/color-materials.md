# Color And Materials

## Palette Roles

- Base: near-black, graphite, white, cool gray.
- Clinical: cyan, blue-green, desaturated teal.
- Alert: restrained red, amber, or orange for risk and warnings only.
- Data: use distinct but muted series colors, never a one-note neon palette.
- Biomedical: off-white, pale blue, muted green, soft tissue pink used sparingly.

## Material Cues

- Matte polymer and black composite for wearable robotics.
- Brushed metal and machined aluminum for fixtures and actuators.
- Semi-transparent overlays for sensing, simulation fields, and musculoskeletal layers.
- Technical fabric and straps for soft exosuits.
- Clean clinical surfaces for rehabilitation and biomedical contexts.

## Use Rules

- Keep contrast high enough for academic presentation.
- Reserve saturated accent color for active state, intervention, abnormality, or key result.
- Do not let style colors compromise plot distinguishability.
- Use grayscale first, then add signals.

## Local Asset-Derived Colors

The livestream CSS projects repeatedly use these functional color roles:

- Dark base: `#000`, `#1E1E1E`, `#303030`, `#373737`.
- Light base: `#fff`, `#a8a8a8`, `rgb(201, 207, 193)`, `rgb(245, 243, 242)`.
- Blue/cyan signal: `rgb(8, 126, 204)`, `rgb(16, 73, 143)`, `rgb(128, 198, 255)`, `rgb(166, 244, 255)`.
- Teal/green signal: `rgb(0, 138, 143)`, `rgb(2, 135, 96)`, `rgb(138, 230, 181)`.
- Amber/yellow signal: `rgb(230, 187, 0)`, `rgb(245, 193, 120)`, `rgb(250, 192, 61)`, `rgb(255, 243, 102)`.
- Red alert: `rgb(209, 49, 42)`, `rgb(227, 64, 57)`, `rgb(242, 94, 65)`.

For research visuals, use these as semantic accents: blue for measurement, teal/green for valid state, amber for attention, red for limit/error.
