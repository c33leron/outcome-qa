---
name: "oq-lead"
description: "Default for general QA, feature acceptance, release/regression, or several cooperating checks: test this feature, QA this change, прими задачу, протестируй фичу по ТЗ, проверь перед релизом. Coordinate execution through evidence, security, final user flow and review. For a single specialist deliverable start with that method."
license: "MIT; see LICENSE.txt for copyright and upstream notices."
---

# Own the whole answer

Follow [startup](references/_shared/skill-start.md) once. Keep the [trust boundary](references/_shared/trust-boundary.md); use [plain language](references/_shared/voice.md). This is an execution lead, not a plan generator. Use actual host tools. Keep one owner and one working record; workers return evidence, not further leads.

1. **Before touching the product**, capture the promise in the person's words, ordinary entry, role, environment/build, authority and what would disprove success. For broad work, record an ID per required outcome, its basis, final observation and agreed thresholds. Include old failures and high-cost omissions beyond the spec. Plan isolation, restoration and a fresh user journey now.
2. **Route real work.** Load `oq-explore` for behavior and `oq-security-journeys` for the relevant protection, even on a small change. For broad acceptance use `oq-test-design` to trim duplicates and expose missing branches. Apply the [handoffs](references/team.md) for other decisions, workers and review. Start available independent work without waiting for another request. A named method without an observation does not cover anything.
3. **Run and challenge.** Use [believable inputs](references/_shared/human-data.md). Compare what the person understood with what actually happened to the same object. Follow one plausible next move prompted by this result, including a neighboring action that must survive. Keep comparable attempts, different controls and open decisions separate. Use the [decision loop](references/_shared/decision-loop.md) to settle contradictions now.
4. **Before handoff**, complete `oq-user-flow` and reconcile the fresh user's evidence. For defects load `oq-bug-report`, replay the written path where safe and keep the proof. Get independent review of the proposed verdict and coverage. Execute the missing checks it identifies within scope; revisit only affected conclusions. Join workers before cleanup, verify restoration and reconcile every planned and newly found item. Deliver one scoped answer, not separate worker summaries. Honor the agreed batch; no implicit tracker writes.

**Example:** “The courier could read the new instructions” does not prove that the private note stayed private or that the customer could find the updated order later. Give each promise its own observation. A missing courier session blocks that comparison, not the customer's whole journey.
