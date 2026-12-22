# Keep the whole requested scope visible

Use this for a batch, large feature or multiple requirement sources. A narrow check keeps the same reasoning in conversation; no mandatory ledger is needed.

## Establish what “all” refers to

- Identify the selected tasks and material acceptance criteria by stable IDs or unambiguous labels. Read the next page/cursor when the source is paginated; check whether a tool truncated the document or only returned a search excerpt.
- Distinguish the complete selected set from the subset currently available. If twelve tasks are requested but only five have been retrieved, five completed checks cannot establish acceptance of twelve. Continue useful work without disguising the retrieval gap.
- Resolve duplicate, superseded and changed requirements before counting them. Owner acceptance with disclosed gaps, board status and a completed QA check are different facts.
- Keep relevant roles, environments and versions separate. Bind actor/tenant to the actual session, not the intended login or account label. An Admin control may diagnose a blocked HR journey but does not satisfy HR coverage. Retain that obligation and continue independent checks.

## Connect rules to observations

For each material rule, record the relevant check and its current outcome: executed with evidence, partial, blocked, not run or unresolved expectation. Several checks may cover one rule; one check may support several rules only when its observation actually establishes each. Case count alone is not coverage.

For stateful work, keep a short outcome contract:

> Actor / entity → intended action → what may change → what must remain → allowed effect count → independent observation.

Example: replacing one item may change its ID, description and total price, but must preserve the selected neighboring items and the user's budget rule. A success toast is not evidence for all these properties.

Do not manufacture percentages with an unknown denominator. Before a scope/actor/channel change, use the [decision loop](_shared/decision-loop.md): preserve the original selection and distinguish diagnostic controls from its coverage. Record agreed additions/removals; an attractive unrelated check does not replace unfinished requested work. Blocked, interrupted or unreached checks remain gaps, not PASS.

## Optional full-plugin result helper

When the full Outcome QA plugin and Python are available, the read-only [result helper](../../../scripts/qa_result.py) checks a saved report against its [schema](../../../schemas/run.schema.json), local artifact hashes and declared completeness. Resolve `../../scripts/qa_result.py` from the skill directory that contains this `SKILL.md`, not from the user's project working directory. Use its resolved absolute path:

```sh
python3 <resolved-helper-path> check <authorized-run-report.json> --format json
```

For a known set of required checks, `scope.required_check_ids` can declare their IDs. A missing required check remains a gap instead of disappearing from the total. This is only a declaration: the helper cannot discover omitted requirements, certify the chosen checks or establish the truth of their observations. Without an explicit inventory, the result covers only the reported checks.

For a multi-step acceptance run with an authorized saved plan, keep the pre-run inventory in a separate file. Freeze the required checks and their acceptance criteria before execution. Example v1 plan:

```json
{
  "version": 1,
  "run_id": "dispatch-acceptance-17",
  "target": {"environment": "staging", "build": "release-17", "actor": "dispatch-editor"},
  "required_check_ids": ["find-from-board", "phone-publish", "fresh-reader-view"],
  "criteria": {
    "find-from-board": {"expectation": "The editor finds the dispatch from the board.", "basis": "Editor journey AC-1"},
    "phone-publish": {"expectation": "A phone editor can publish a revision.", "basis": "Supported device AC-2"},
    "fresh-reader-view": {"expectation": "A reader opening the dispatch sees the saved title.", "basis": "Publication AC-3"}
  }
}
```

Attach the observations to these IDs in the run report. From the full plugin root, compare against the original inventory:

```sh
python3 scripts/qa_result.py check run.json --plan pre-run-plan.json --format json
```

The run ID, environment, actor and build must match exactly. Set the build to JSON `null` in both files when unknown. The plan still applies and the output warns that build attribution is unverified. A known/unknown build pair, conflicting targets and malformed plans yield `INVALID`.

The preferred `criteria` map covers exactly the required IDs. Carry its expectation and basis strings verbatim into the corresponding checks. Changing a saved-result expectation into a check for a success message under the same ID yields `INVALID`; the summary still lists other reported failures. An ID-only plan counts missing checks but cannot detect a rewritten expectation. With either plan, required IDs declared separately in the report also count. Dropping `phone-publish` yields `INCOMPLETE`, or `FAIL_WITH_GAPS` alongside a recorded failure.

Keep the preserved original and document the reason for each approved new revision. The helper trusts the plan supplied at comparison time. It cannot establish when it was written, detect a risk omitted in both files, or tell whether a direct URL proves discoverability. Read the underlying observations for substantive acceptance.

Check that the helper and schema actually exist before using them. A standalone skill installation or a pasted playbook may not include either; continue with a clear conversational coverage record rather than claiming helper verification or installing a new framework automatically. Missing Python blocks the helper, not independent QA work.

## Optional state-transition checker

For a stateful claim with authorized before/after JSON object snapshots, the full plugin's [transition checker](../../../scripts/check_transition.py) can compare explicit constraints. It executes no product actions:

```sh
python3 <plugin-root>/scripts/check_transition.py check --before before.json --after after.json --contract contract.json --format json
```

A minimal contract binds the entity in both snapshots and names the intended change and protected state:

```json
{
  "version": 1,
  "goal": "Change one record's text without changing its budget",
  "identity": [{"path": "/record/id", "value": "note-1"}],
  "rules": [
    {"id": "only-requested", "op": "only_changes", "paths": ["/record/text"]},
    {"id": "new-value", "op": "equals", "path": "/record/text", "value": "desired"},
    {"id": "budget-stable", "op": "unchanged", "path": "/record/budget"}
  ]
}
```

`only_changes` compares the supplied snapshots except the listed subtrees; use equivalently complete projections. An `equals` rule checks the after-value, `unchanged` compares both, and `length_delta` with a `path` and integer `delta` checks a collection's count change. These rules do not establish semantic correctness or exactly-once behavior beyond the observed data.

A missing/mismatched identity or unavailable rule data is incomplete evidence, not a wrong-object PASS/FAIL; known mismatches remain visible alongside gaps. Any PASS is limited to these snapshots and selected constraints, not their authenticity, live persistence or data omitted from them. Without the helper, make the same bounded before/after comparison directly; do not claim a machine check.

For a cumulative report, also pass `--previous earlier.json` with a distinct earlier snapshot of the same run and target. Keep unfinished obligations, previous failure IDs and their proof; record a successful retry separately. A replacement FAIL → PASS makes the comparison invalid. A new build or an evidence-backed correction needs a separate assessment retaining the earlier result, not a silent edit. Without snapshots, compare the actual prior record to the draft yourself.
