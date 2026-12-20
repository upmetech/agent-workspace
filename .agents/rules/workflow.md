# Development workflow

Follow the [workflow skill](../skills/workflow/SKILL.md) for each change.
Agree on the intended result and a way to verify it. For changes spanning
repositories or altering public behavior, document the design, dependencies
and acceptance checks before implementation. Keep specs in
`docs/superpowers/specs/` and plans in `docs/superpowers/plans/`.

Preserve other contributors' changes. Work on an isolated branch for each
repository. Keep local evidence under `tmp/<epic>/`. Explain what you tested,
what remains uncertain and any migration steps. Obtain explicit authorization
before merging, publishing a release or accessing production.
