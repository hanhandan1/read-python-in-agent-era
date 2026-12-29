[简体中文](../../appendix/review.md) · [Contents](../SUMMARY.md)

# Reviewing an agent delivery

## Copy this change brief

```text
Expected behavior and a concrete input
Behavior that must remain unchanged
Files and operations in scope
Excluded resources and external actions
Acceptance checks and expected evidence
Failure handling and rollback
```

Start with the smallest input you can reproduce. Find the entry, follow one value through the call chain, locate the side effect and return to the displayed result. For each changed module ask which requirement it serves.

## Before merging

- [ ] Compare the changed file list with the brief and inspect individual hunks.
- [ ] Locate writes, requests and tool executions. Check the actor, approval and failure path.
- [ ] Test absent keys, None, zero, empty text and False separately.
- [ ] Examine default arguments, class attributes, cache keys and logs for cross-user sharing.
- [ ] Check SQL parameter binding and rollback on a failed transaction.
- [ ] Verify timeouts, cost limits, stopping conditions and duplicate effects on retry.
- [ ] Match tool names, arguments, intent, call IDs and results.
- [ ] Reproduce empty, partial and exceptional outcomes with independent tests.
- [ ] Exclude credentials, private conversations, documents, caches and local paths.

## Review a tempting change

A proposal replaces all with any to improve recall. Sunday return alone may hide the regression. Try weekend replacement. One source may match the day and another the service.

<details><summary>Sample review</summary>

A larger candidate set does not establish that one rule supports both conditions. Add the combined negative case. Retain access filtering and show evidence for zero, one and conflicting hits.

</details>
