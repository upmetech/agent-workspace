---
name: workflow
description: Use when planning, implementing or handing off a repository change.
---

# Deliver a change

1. Read the local [project guidance](../../rules/project.md). Locate the
   canonical checkout in `src/`. Inspect its status and verify its remote
   against the project registry.
2. Use the [kanban skill](../kanban/SKILL.md) to claim the deliverable.
   Link the spec and plan when applicable. Map each step to a card.
3. Refresh the clean default branch with a fast-forward update. Create a
   dedicated branch and worktree under `src/worktrees/<name>/`. If local
   changes prevent an update, preserve them and explain the blocker.
4. Reproduce the problem or write a failing acceptance test. Make the smallest
   change that satisfies the check. Run the focused check again and follow
   the repository's verification instructions. Review the diff for stray
   files, secrets and unintended behavior.
5. Record the branch, checks and limitations on the card. When authorized
   to open a pull request, include the user-visible result, verification
   steps and any rollout constraints. Link the request on the card.
6. Confirm the merge or acceptance of work delivered directly. Complete the
   card and summarize the result for the requester.
