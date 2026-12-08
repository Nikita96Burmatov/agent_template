# v5.3 — Local Evals & Observability

Python 3.11+, standard library only. Run from project root. The parent agent serializes all writes to the journal; subagents return evidence to the parent. Do not run concurrent observe.py writers. No network export. Keep `.harness-runs/` out of version control (add to existing .gitignore or local Git exclude after approval). Do not include secrets, personal data, full prompts, command arguments or raw output in evidence references. The journal is local and editable, not a tamper-proof audit log.

For each non-trivial workflow, use a unique run ID. Record each real delegated task before starting, its result after completion, and actual applicable quality gates. Use a separate orchestrator task for final checks. Never replay destructive commands for telemetry. If instrumentation fails, report the gap; do not manufacture evidence. Use only approved commands. `check` executes argv directly from project root, streams output, records actual exit code and elapsed time, and propagates failure. It does not store stdout/stderr. A check name is a logical ID, not proof of semantic adequacy. Use the real project command rather than a placeholder. Use fresh IDs for retries, repeat all relevant required checks and link `--retry-of`. Do not record a failed task as PASS. Register every approved acceptance criterion; use NOT_RUN until verified, cite test/spec identifiers without sensitive data. Requirement status and skill usage are self-reports, not independently verified. Token usage is optional, from trusted runtime exports only; never estimate or double count. Absence is null, not zero. The CLI does not capture native Codex traces or costs automatically.

Example (replace commands with actual project scripts):

```bash
python3 harness/observability/observe.py run-001 start --workflow feature
python3 harness/observability/observe.py run-001 task-start dev-1 developer --required-check typecheck
python3 harness/observability/observe.py run-001 requirement REQ-1 NOT_RUN --evidence pending
python3 harness/observability/observe.py run-001 check dev-1 typecheck -- npm run typecheck
python3 harness/observability/observe.py run-001 task-end dev-1 PASS --skill role-developer-implementation
# After actual requirement verification:
python3 harness/observability/observe.py run-001 requirement REQ-1 PASS --evidence test-id
python3 harness/observability/observe.py run-001 finish PASS
python3 harness/observability/observe.py run-001 report
```

The example is deliberately short; real workflows must log all delegated stages and final checks. Use FAIL/BLOCKED if necessary. PASS requires at least one task, actual command evidence, all declared task checks passing, no unresolved tasks, and all registered requirements passing. This cannot detect undeclared requirements/checks or dishonest evidence. A retry supersedes a previous failed task only when a linked retry passes; the parent must verify equivalent scope. Report command exits nonzero for failed/blocked/invalid runs. OPEN is not success. No automatic timeout or recovery after interrupted commands. Logs can be deleted manually after review; no background service. For usage, optionally record non-overlapping verified input/output totals with `usage --input-tokens N --output-tokens N --source provider-export-id`. Durations for tasks are wall-clock intervals including waiting; command durations are monotonic elapsed time.

Run regression tests: `python3 harness/observability/test_observe.py`.
