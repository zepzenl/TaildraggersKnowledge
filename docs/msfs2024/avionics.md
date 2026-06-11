# Avionics

This starter page collects MSFS 2024 avionics research for Taildraggers projects.

## Working Title Avionics

Working Title avionics are commonly used in modern MSFS aircraft and may expose reusable simulator-supported patterns. Prefer documented SDK behavior, default assets, and configuration references over copied proprietary aircraft files.

## Garmin G3X

For Garmin G3X Touch research, document:

- Reference aircraft and package paths inspected.
- `panel.xml` and `panel.cfg` entries that place instruments.
- HTML/JS instrument package references.
- Required electrical, simvar, and event dependencies.
- Display size, aspect ratio, bezel assumptions, and model placement constraints.

## Panel Research

When inspecting `panel.xml` or `panel.cfg`, record:

- Instrument names and package references.
- Screen dimensions and placement coordinates.
- Linked behaviors, templates, and local variables.
- Dependencies that are default/shared versus aircraft-specific.

## Safe Reuse

- Safe: notes, file maps, SDK-documented patterns, default MSFS references, and original configuration written by the team.
- Requires permission: files copied from freeware or third-party aircraft.
- Do not copy: payware, encrypted, DRM-protected, or license-restricted aircraft assets.

## Reference-Aircraft Workflow

1. Identify aircraft with the target avionics.
2. Record local path placeholders, not private absolute paths.
3. Map relevant panel, model, behavior, and avionics files.
4. Separate reusable patterns from protected files.
5. Write a recommended implementation path for the target aircraft.
