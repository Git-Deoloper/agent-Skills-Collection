---
name: debug-to-test
description: Reproduce a software defect, isolate its root cause and add a minimal regression test. Use when debugging a failing test, bug report, crash or incorrect output in a repository.
---

# Debug to test

1. Record expected behavior, actual behavior, environment and a minimal reproducer. Do not guess a fix based only on an error string.
2. Inspect the relevant implementation and existing tests. Reproduce in an isolated environment without secrets or destructive commands.
3. Add a focused regression test that fails for the known defect. If unable to reproduce, explain the blocker and propose a diagnostic test instead.
4. Apply the smallest change that addresses the root cause; preserve public API and unrelated behavior. Run the targeted and broader relevant tests.
5. Report reproduction, files changed, before/after result, exact test commands and unverified cases. Never claim a test passed without observing its result.

Example: rounding produces an extra cent. Use an exact boundary input, assert the expected minor units, and avoid an unrelated refactor.
