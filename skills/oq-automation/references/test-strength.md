# Review whether the test can detect the defect

Use this for ordinary test implementation and code review. Start with the test's product claim and inspect the mechanisms needed to assess it. An explicit audit of whether an oracle, judge, metric or release gate can be trusted belongs to `oq-checker-audit`; this reference is not a separate competing evaluator-audit workflow.

## Common blind spots

- Assertion checks a locator object, nonempty text or HTTP status instead of the promised outcome.
- UI success is optimistic; no observation establishes the server write or later rendering.
- Expected and actual values use the same faulty parser or helper.
- Wrong subject/object passes because all expected words occur somewhere.
- Conditional test paths or swallowed exceptions remove the only meaningful assertion.
- Empty collections, missing rows or skipped steps produce a vacuous “all passed”.
- Mock replaces the component or boundary the test claims to exercise.
- Negative assertion never demonstrates that the selector/control can succeed.
- State leaks from a previous test; cleanup is not independently verified.

## What would this test let through?

Trace an actual assertion from setup to the CI command. Check collection, the branch that reaches it, and whether the assertion is awaited and reported by the runner. Before a negative assertion, establish that the correct list has finished loading and the same observation can find an allowed record. A transient empty list is not a denial check.

Start with the evidence already available:

1. **Code and trace:** Walk a concrete wrong result through the assertion. If an empty list skips the loop, say why the code permits a false pass. Don't claim execution that never happened.
2. **Recorded result:** If the project already has an incorrect response and a healthy one, run the same checker against both when feasible. Replaying data checks that comparison, not the browser, current backend or deployment.
3. **Known regression:** If an approved pre-fix build or preserved real reproduction is available, keep the assertion unchanged and compare equivalent attempts. Check that the failing run reached the intended observation and the corrected path met the original rule. A setup crash, missing dependency or unrelated timeout proves no sensitivity.

When only a healthy result is available, run the real scenario and report the narrower evidence. Don't edit the product, flip an expectation, intercept the tested response, manufacture a broken build or add disposable red tests to the suite to claim the check works. A mock may isolate another dependency at a lower layer; state exactly what it removes from coverage.

If a material release decision still relies on an uncertain checker, supply the contract, test code, sample input and observed result to `oq-checker-audit`. For independent review send the same evidence to the available test reviewer; the executor, not a context-only reviewer, runs any required follow-up.
