## Memory (evomem)
- **Recall**: `evomem-recall` hook auto-injects matching memories at turn start. For deeper lookup, run `evomem think --knowledge ~/.evomem-kb --json "<query>"`.
- **Capture**: Before replying, run `evomem capture --knowledge ~/.evomem-kb --title "<short title>" "<concise lesson>"` whenever:
  1. the user corrects you or states a durable preference/convention,
  2. you solve a non-trivial bug with a reusable root cause, or
  3. a cross-project tooling/architecture decision is made.
- Skip capture for one-off task details or facts already in the repo.
