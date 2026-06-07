# Livestream Interface System

Use this file when translating the local livestream visual projects into academic slides, dashboards, posters, or web demos.

## Observed Layout Grammar

- Large central content window with heavy framing.
- Narrow side rails for secondary information.
- Strong corner labels and small metadata blocks.
- High contrast dark viewport against light or themed surround.
- Layered background: atmospheric or textured field behind a clean readable content panel.
- Event/status message modules with compact typography, left accent bars, rounded message containers, and controlled shadows.

## Academic Translation

Use the central window for the scientific object:

- Simulation viewport.
- CAD or product render.
- Gait video frame.
- Main result plot.
- Musculoskeletal model.

Use the side rails for structured metadata:

- Trial ID.
- Participant group.
- Controller state.
- Device mode.
- Sampling rate.
- Model confidence.
- Safety state.
- Current gait phase.

Use the bottom strip for temporal information:

- Gait cycle timeline.
- Phase segmentation.
- Signal legend.
- Intervention onset.
- Metric summary.

## Panel Recipes

### Simulation Control Slide

- Left rail: subject, model, trial, controller.
- Center: digital human or motion sequence.
- Right rail: live metrics and confidence.
- Bottom: gait phase timeline and key events.

### Hardware Breakdown Slide

- Center: exploded exoskeleton or soft exosuit diagram.
- Top tag: subsystem name.
- Side rail: part IDs and material zones.
- Bottom strip: force path or actuation sequence.

### Experiment Monitoring Dashboard

- Main viewport: camera/CAD/simulation state.
- Compact plot stack: GRF, EMG, joint angle, torque.
- Status modules: sensor health, data sync, safety limit, trial progress.

## CSS-Derived Motion Rules

The local CSS uses quick entry animation and long system fades:

- Use 0.3-0.5 s for message or panel entry.
- Use rotateX, opacity, or clipped reveal for compact modules.
- Use 15-30 s fades only for ambient or persistent system messages.
- Avoid making research figures dependent on animation for comprehension.
