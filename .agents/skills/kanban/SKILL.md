---
name: kanban
description: Use when creating, claiming, updating or closing a workspace task.
---

# Coordinate a task

Look in `kanban/board/epics/` for the request. If missing, create a Markdown
file with a unique title in YAML front matter and describe the outcome and
scope below it. Use that exact title in each card's `epic` field.

Create a card in `kanban/board/1-backlog/` with a unique kebab-case filename.
For example, `api-export-csv.md` could contain the following.

```markdown
---
title: "Export search results as CSV"
epic: "Search exports"
agent_status: inactive
depends_on: []
---

- [ ] Verify that commas and quotes survive a round trip.
```

1. Check that each dependency in `depends_on` names a card in `4-done/`
   by filename without the extension. Confirm the card is unclaimed.
2. Move the file to `2-in-progress/` without overwriting an existing file.
   Set `agent` to your identifier and `agent_status` to `busy`.
3. Check off work and append evidence. If blocked or waiting for a pull
   request to merge, record the reason or URL and mark the card `idle`.
4. On completion mark the card `idle` and move it to `4-done/`. For a
   canceled request, record why and move it to `5-canceled/`.
5. When archiving, retain each file's folder and name under `kanban/archive/`.
