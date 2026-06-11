# MSFS 2024 Package Structure

This is a starter overview of common Microsoft Flight Simulator package structure. Expand it as Taildraggers projects produce verified examples.

## Common Files And Folders

- `manifest.json`: Package metadata such as title, creator, version, package type, and dependencies.
- `layout.json`: File manifest used by the simulator to locate package contents.
- `SimObjects/`: Aircraft, ground vehicles, boats, and other sim objects. Aircraft commonly live under `SimObjects/AirPlanes/`.
- `PackageDefinitions/`: Project definitions used by SDK tooling and package builds.
- `html_ui/`: JavaScript, HTML, CSS, and instrument UI resources.
- `ModelBehaviorDefs/`: XML behavior templates and component definitions.
- `effects/`: Visual effect definitions and supporting files.
- `sound/`: Sound packages, sound XML, and related assets.
- `texture/`, `model/`, and `panel` folders: Aircraft-specific textures, model configuration, glTF/bin model files, panel configuration, and instrument placement.

## Notes

- Package layout varies by aircraft, scenery, livery, and toolchain.
- Treat payware package structures as research references unless permission allows reuse.
- Record verified package maps in `data/package_maps/`.
