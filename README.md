# pincer-testbed

End-to-end integration test bed for [`pincer`](https://github.com/alfredjbclaw/pincer).

A deliberately small Python CLI with a handful of seeded issues. Used by pincer's
integration test to verify the full Mission → Goal → Control → Agent → Sandbox → PR
pipeline produces correct fixes against a real GitHub queue.

## Layout

- `src/` — the CLI
- `tests/` — pytest suite (runs via `make test`)
- `.github/workflows/ci.yml` — green-baseline CI
- `Makefile` — `make test`, `make lint`

## Running the integration test against this repo

From the pincer checkout:

```sh
keeper run alfredjbclaw/pincer-testbed
```

Or with explicit overrides:

```sh
python3 ~/Projects/pincer/tools/runtime_adapter.py \
    --workdir ~/Projects/pincer-testbed \
    --prompt-file /path/to/brief.md
```

## Seeded issues

See [issues](https://github.com/alfredjbclaw/pincer-testbed/issues). Each has a
known-correct fix. The integration test snapshots the orchestrator log + the
opened PR diffs for regression.
