---
name: evomem
description: Recall, capture, or curate durable knowledge in the local evomem knowledge base. Use when checking past decisions, preferences, or cross-project history; saving a lesson or fact to memory; or organizing and validating KB notes.
---

# evomem

Knowledge store root: `KB="${EVOMEM_ROOT:-$HOME/.evomem-kb}"`.
Pass `--knowledge "$KB"` on every command so calls work from any workspace. Pass `--json` when parsing output.

## Recall

1. Run `evomem think --knowledge "$KB" --json "<query>"` for synthesized facts with citations and gaps.
2. When `think` reports gaps or exact matches are needed, run `evomem search --knowledge "$KB" --json "<query>"`.
3. Fetch full text with `evomem doc --knowledge "$KB" <slug>`, or traverse links with `evomem graph-query --knowledge "$KB" --json <start>`.

**Done when:** Every recalled claim cites a returned slug, or missing knowledge is stated explicitly.

## Capture

- **Quick fact or lesson:** Run `evomem capture --knowledge "$KB" --title "<title>" "<text>"`. This writes to `inbox/` and indexes immediately.
- **Structured note (decision, entity, session):** Read [`REFERENCE.md`](REFERENCE.md) first for frontmatter schema and edge types. Write the `.md` file under `$KB`, then run:
  ```bash
  evomem validate --knowledge "$KB" "<path>" && evomem sync --knowledge "$KB"
  ```

**Done when:** `capture` exits 0, or both `validate` and `sync` exit 0.

## Curate

Disk is the source of truth; `.evomem.db` is the index.

1. Read [`REFERENCE.md`](REFERENCE.md) for valid frontmatter types and flags.
2. Edit, merge, or move `.md` files in `$KB`.
3. Run `evomem validate --knowledge "$KB" --all && evomem sync --knowledge "$KB"`.

**Done when:** `validate --all` and `sync` both exit 0.
