# Codex Workflow

Use this repository as the shared memory for Taildraggers MSFS 2024 research and implementation work.

## Working With Codex

1. Start from the relevant README or project folder.
2. Ask Codex to inspect existing notes before creating new ones.
3. Ask Codex to write research findings as markdown reports.
4. Keep changes small, reviewable, and focused on one project or topic.
5. Use templates from `docs/templates/` and `docs/collaboration/` when handing off work.

## Adding Research Notes

- Create notes under the matching topic or project folder.
- Include the goal, source paths inspected, file map, important files, findings, risks, and open questions.
- Record whether files are safe to reuse, need permission, or should not be copied.
- Prefer placeholders for local paths unless the path is intentionally shared.

## Handing Off Work

- Use `docs/collaboration/teammate_handoff_template.md`.
- Include the next Codex prompt so another teammate can resume quickly.
- Link to supporting research reports, screenshots, and file maps.

## Protected Aircraft Files

- Do not copy protected aircraft packages into this repo.
- Do not bypass encryption or DRM.
- When researching local aircraft files, document findings instead of copying protected files.
- Only reuse aircraft files when license or permission is explicit.

## Branches and PRs

- Use branches for meaningful changes.
- Use the GitHub connector workflow available in Codex for commits and pull requests.
- Do not rely on the `gh` CLI in this workspace unless it is later installed.
