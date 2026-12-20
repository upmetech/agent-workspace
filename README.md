# Agent Workspace

A shared starting point for projects that use [Agent CLI](https://github.com/upmetech/agent-cli).
The CLI installs instructions and a file-based kanban workflow from a stable
release of this repository. A project can keep its own rules, skills and history
while receiving updates.

## Start a project

After the first stable releases are available, install the trusted CLI binary
for your platform. From a new empty directory, run `agent-cli sync`, customize
`.agents/rules/project.md` and run `agent-cli doctor`. A repeat sync with the
same settings and release should leave a clean workspace unchanged.

| Path in this repository | Role |
| --- | --- |
| `AGENTS.md`, `CLAUDE.md`, `KIMI.md` | Managed entry points |
| `.agents/rules/workflow.md`, `.agents/rules/kanban.md` | Managed conventions |
| `.agents/skills/workflow/`, `.agents/skills/kanban/` | Managed skills |
| `.agents/rules/project.md` | Starter text that the project owns after creation |
| `agent.toml` | Release metadata read by the CLI |

The CLI generates each project's own `agent.toml` and creates the directories
for documentation, task tracking and repository checkouts. Add custom skills
in separate directories. Sync can restore managed files, so move local
customizations out of protected paths before upgrading.

## Check a candidate

Run the following command at the root of this checkout using a trusted
build of [Agent CLI](https://github.com/upmetech/agent-cli).

```sh
agent-cli check-reference
```

The command runs offline. It checks the required documents, skill headers,
file layout and release metadata without installing the checkout or changing
the project. Development snapshots may use `UNRELEASED` in either digest field.
No build tools or Python installation are required in this repository.

## Prepare a stable release

1. Publish the approved engine release in `upmetech/agent-cli` first. Obtain
   both binaries from that release and verify their provenance. Compute
   `shasum -a 256 agent-cli-darwin-arm64 agent-cli-linux-amd64`.
2. In `agent.toml`, set `engine.version` to the engine version without the
   leading `v`. Copy the macOS ARM64 digest to `sha256_darwin_arm64` and
   the Linux AMD64 digest to `sha256_linux_x86_64`. Set `workspace.version`
   to the new workspace version, which can differ from the engine version.
3. Run `agent-cli check-reference --release` on the proposed commit. This checks file layout,
   version syntax and both digest formats. Independently compare both values
   with the approved binaries. The offline checks do not download assets.
4. Require independent owner approval, protected branches and tags, and
   restricted release permissions. Publish a stable GitHub release from
   the approved commit in `upmetech/agent-workspace` with the matching
   `vX.Y.Z` workspace tag. Keep previous tags intact for upgrades.

The CLI resolves the stable tag to a commit and reads the GitHub tree and
contents at that revision. Publish the tracked files directly from Git.

## License

[Apache License 2.0](LICENSE)
