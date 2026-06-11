#!/usr/bin/env python3
"""Validate the TaildraggersKnowledge repository layout.

The script is intentionally conservative: it reports issues and never deletes
or modifies files.
"""

from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_DIRS = [
    "docs",
    "docs/collaboration",
    "docs/msfs2024",
    "docs/aircraft",
    "docs/aircraft/grravel/g3x_retrofit",
    "docs/templates",
    "scripts",
    "data",
    "data/references",
    "data/package_maps",
    "data/variables",
    ".codex",
]

KEY_DOCS = [
    "README.md",
    "docs/README.md",
    "docs/index.md",
    "docs/conventions.md",
    "docs/collaboration/codex_workflow.md",
    "docs/collaboration/teammate_handoff_template.md",
    "docs/collaboration/research_report_template.md",
    "docs/msfs2024/package_structure.md",
    "docs/msfs2024/avionics.md",
    "docs/aircraft/grravel/g3x_retrofit/README.md",
    ".codex/instructions.md",
    ".codex/setup.sh",
]

FORBIDDEN_DIR_NAMES = {
    "encrypted_payware",
    "extracted_payware",
    "payware_dump",
    "decrypted",
    "drm_bypass",
}

RISKY_BINARY_SUFFIXES = {
    ".dds",
    ".ktx2",
    ".glb",
    ".gltf",
    ".bin",
    ".bgl",
    ".fsarchive",
    ".spb",
    ".wav",
    ".png",
    ".jpg",
    ".jpeg",
    ".psd",
    ".blend",
    ".fbx",
    ".zip",
    ".7z",
    ".rar",
}

LARGE_BINARY_BYTES = 25 * 1024 * 1024


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def check_required_dirs() -> list[str]:
    return [
        f"Missing required directory: {name}"
        for name in REQUIRED_DIRS
        if not (ROOT / name).is_dir()
    ]


def check_key_docs() -> list[str]:
    return [
        f"Missing key document: {name}"
        for name in KEY_DOCS
        if not (ROOT / name).is_file()
    ]


def check_forbidden_dirs() -> list[str]:
    issues: list[str] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts:
            continue
        if path.is_dir() and path.name.lower() in FORBIDDEN_DIR_NAMES:
            issues.append(f"Forbidden or risky folder present: {rel(path)}")
    return issues


def check_large_binaries() -> list[str]:
    issues: list[str] = []
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix in RISKY_BINARY_SUFFIXES and path.stat().st_size >= LARGE_BINARY_BYTES:
            size_mb = path.stat().st_size / (1024 * 1024)
            issues.append(f"Large risky binary file: {rel(path)} ({size_mb:.1f} MB)")
    return issues


def main() -> int:
    checks = [
        *check_required_dirs(),
        *check_key_docs(),
        *check_forbidden_dirs(),
        *check_large_binaries(),
    ]

    if checks:
        print("Repository validation failed:")
        for issue in checks:
            print(f"- {issue}")
        return 1

    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
