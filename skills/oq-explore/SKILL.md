---
name: "oq-explore"
description: "Exercise a specific behavior, investigate a symptom or explore a focused UI, API or integration scenario: прогони сценарий, проверь поведение кнопки, исследуй сбой. For general feature acceptance use oq-lead; for a claimed fix use oq-retest; for writing a card use oq-bug-report."
license: "MIT; see LICENSE.txt for copyright and upstream notices."
---

# Test the outcome, not the confirmation

Follow [startup](references/_shared/skill-start.md), the [trust boundary](references/_shared/trust-boundary.md) and [clear language](references/_shared/voice.md). For general acceptance, join **oq-lead**. On a direct execution own the same security, final user journey and independent review. An assigned worker returns its part instead.

1. **Prepare.** Establish role, environment/build, ordinary entry, permitted actions and completion criteria. Identify what changes, what must survive and the allowed effect count. Resolve ambiguity with [oracle heuristics](references/oracle-heuristics.md). For multi-actor work, agree [ownership](references/workflow-composition.md) first. Use [realistic inputs](references/_shared/human-data.md); register owned fixtures and restoration values during [setup](references/environment-bootstrap.md).
2. **Watch the person.** Begin where they would actually start. Follow each recipient through finding, acting and recognizing success. On a supported small screen, activate the critical control there. Use [human journeys](references/human-journeys.md) and [frontend state](references/frontend-state.md) to compare the rendered state, feedback and recovery with the actual effect. Treat an inherited route as guided. Keep the fresh **oq-user-flow** brief separate.
3. **Explore beyond the specification.** Even on one control, act on the product's response. If the person hesitates, what might they try next? Test a plausible correction, interruption or retry and a neighbor sharing state. Verify the protection and legitimate action with **oq-security-journeys**. Reopen the same entity, play the content or observe the terminal job. Use [fault models](references/where-bugs-live.md), [outcome tracing](references/outcome-tracing.md), [API contracts](references/api-and-state.md) or [other surfaces](references/surface-extensions.md) where relevant.
4. **Reconcile.** Bind evidence to outcome ID, actor and build. Separate policy questions, observed friction and defects. Use **oq-bug-report** or the [standalone fallback](references/defect-report.md) for reproduction. Compare the [original plan](references/scope-and-coverage.md) with all attempts, then verify cleanup and honor the delivery milestone. Use [readiness](references/release-readiness.md) or an authorized [session note](references/session-note.md).

**Example.** A confirmation appears but the item disappears after reopening. Keep the observed loss even if eligibility for today's date is undecided. A deep link into the recipient's item proves only what happens from that link.
