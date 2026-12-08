# evomem Reference

## Frontmatter Schema

Every structured `.md` file validated by `evomem validate` requires:

```yaml
---
title: Short descriptive title
description: One-line summary of the note
type: note
---
```

Allowed `type` values:
`note` | `session` | `group` | `person` | `place` | `venue` | `event` | `organization` | `company` | `product` | `contact`

## Command Flags

| Command | Key flags |
| :--- | :--- |
| `think <QUERY>` | `--mode <MODE>` (default: `balanced`), `--json` |
| `search <QUERY>` | `--mode <MODE>`, `--limit <N>`, `--min-score <F>` (default: `0.03`), `--json` |
| `capture <TEXT>` | `--title <TITLE>`, `--json` |
| `graph-query <START>` | `--edge <TYPE>`, `--hops <N>` (default: `2`), `--json` |
| `doc <SLUG>` | `--json` |
| `validate [PATH]` | `--since <RFC3339>`, `--all`, `--json` |
| `sync` | `--json` |
| `stats` | `--json` |

## Graph Edge Types

Allowed `--edge` filters for `graph-query`:
`founded` | `invested_in` | `works_at` | `advises` | `attended` | `mentions` | `custom`

## Remote Server

Pass `--server <URL>` or set `EVOMEM_SERVER` to target a running `evomem serve` instance instead of the local `.evomem.db`.
