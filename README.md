# evomem-antigravity

Hybrid persistent memory setup for Antigravity CLI using [evomem](https://github.com/anvie/evomem):

- **Auto-Recall (`PreInvocation` hook)**: Runs `evomem search` at `invocationNum == 0` (~50ms) and injects top 3 matching memories as background context.
- **Auto-Capture (Global rule)**: Instructs the agent to run `evomem capture` on user corrections, durable preferences, reusable bug root causes, and cross-project decisions.

## Contents

- `hooks/evomem-recall.py` — `PreInvocation` hook script (stdlib Python only, fail-open).
- `hooks.snippet.json` — Hook entry for `~/.gemini/config/hooks.json`.
- `AGENTS.snippet.md` — Global rule block for `~/.gemini/AGENTS.md`.
- `skills/evomem/` — `SKILL.md` and `REFERENCE.md` for `~/.gemini/config/skills/evomem/`.

## Install evomem CLI

Using Cargo:
```bash
cargo install evomem
```

Or build from source:
```bash
git clone https://github.com/anvie/evomem.git
cd evomem
make build
```

Initialize your knowledge base (default: `~/.evomem-kb`, override with `EVOMEM_ROOT`):
```bash
mkdir -p ~/.evomem-kb && cd ~/.evomem-kb
evomem init
```

## Setup

1. Copy the hook and skill:
   ```bash
   mkdir -p ~/.gemini/config/hooks ~/.gemini/config/skills/evomem
   cp hooks/evomem-recall.py ~/.gemini/config/hooks/evomem-recall.py
   cp -r skills/evomem/* ~/.gemini/config/skills/evomem/
   ```
2. Merge `hooks.snippet.json` into `~/.gemini/config/hooks.json`.
3. Append `AGENTS.snippet.md` to `~/.gemini/AGENTS.md`.

## Verify

Test the hook directly:
```bash
echo '{"invocationNum":0,"lastUserInput":"python"}' | python3 ~/.gemini/config/hooks/evomem-recall.py
```

End-to-end in Antigravity CLI:
1. Start a new session and state a preference (e.g., *"Always use pnpm instead of npm"*). Verify a new note appears in `~/.evomem-kb/inbox/`.
2. Start another session and ask about that preference. The agent should answer directly without calling a tool.
