# Live agy tests

The complete suite ran with `LOOM_AGY_LIVE=1` and passed, but its log does not show single test
results. The only tests behind that switch are the three below. They were run again in a clean copy
at 8cfaceb08932d1e5d0f17bf5fae556afec9b40d5; each runs `agy plugin validate` on one plugin.

```
LOOM_AGY_LIVE=1 python -m pytest tests/test_sync_codex_manifests.py -v -rs
test_agy_plugin_validate_accepts_committed_plugin[loom-code] PASSED
test_agy_plugin_validate_accepts_committed_plugin[loom-design] PASSED
test_agy_plugin_validate_accepts_committed_plugin[loom-workflow] PASSED
37 passed in 1.41s
```

The lines are selected from the output; no test in the file was skipped.
