# Motion System

## Motion Tone

Use precise instrument-like motion. The animation should feel like a research system initializing, measuring, analyzing, and verifying.

## Timing

- Micro interaction: 120-220 ms.
- Panel reveal: 220-420 ms.
- Graph/data reveal: 400-900 ms.
- System sequence: 1.5-4 s.
- Full explanatory animation: 8-30 s.

## Motion Grammar

- Reveal structure before data.
- Animate from cause to effect: input, sensing, modeling, control, actuation, outcome.
- Use scan lines only as transient measurement cues, not permanent decoration.
- Use axial sliding and exploded views for mechanical assemblies.
- Use gait phase markers, trajectory ghosts, force-vector growth, and heatmap fades for motion simulation.
- Use lock-on, calibration, and confidence-state transitions for model fitting and validation.

## Local CSS-Derived Patterns

- Use compact module entry with `rotateX(-90deg)` to `rotateX(0deg)` plus opacity from 0 to 1 over about 0.4 s.
- Use long `system_fade` sequences for notifications: hold visible, then fade out over 15-30 s.
- Use left accent borders for message/status severity.
- Use rounded message capsules around 4-8 px for compact UI, with larger radii only for avatars or pills.
- Use subtle shadows for layered message cards, not for scientific plots.

## Avoid

- Random glitch effects.
- Excessive shaking, strobing, or flashy neon.
- Motion that makes axes, labels, or statistics unreadable.
