---
name: "oq-bug-report"
description: "Turn QA evidence into reproducible bug reports, simplify unclear reproduction steps, or write a retest comment: оформи баг, заведи дефект, упрости шаги воспроизведения, напиши комментарий по ретесту. Use oq-retest to execute a fix check. Not for translation or proofreading alone."
license: "MIT; see LICENSE.txt for copyright and upstream notices."
---

# Write for someone who never saw the investigation

Follow [startup](references/_shared/skill-start.md), the [trust boundary](references/_shared/trust-boundary.md) and [plain language](references/_shared/voice.md). Drafting uses existing evidence only. Testing, posting and changing status are separate permissions.

## Establish what someone can repeat

- Match the rule and the first wrong result to the same actor, object, version and attempt. Distinguish a broken promise from friction, an open question or a setup failure. Without a supported expectation, report an observation and the open decision, not a confirmed bug. Keep independent defects even when a neighboring rule is undecided.
- During authorized testing, **replay the written steps**, from the stated start, without hidden setup. Remove a dependency only if the shorter route reproduces the failure. Try a close control. Keep essential prior state, exact input method, timing or second actor. Avoid unsafe repeats. Use [realistic owned data](references/_shared/human-data.md).
- Read the card cold: could a colleague find the starting object, choose the right control and tell success from failure? For a disputed or complex path, give an available fresh reader just the card to identify the first guess, not to repeat product actions. Recover missing details or flag the specific gap. Never turn scripts, logs or a guessed shortcut into a verified manual route. Report failures out of comparable attempts and keep contrary results. A single observed failure is not proof of reliable reproduction.

## One defect per card

Use this order in the reader's language unless the project specifies a format. Fold details into equivalent fields rather than dropping essential conditions. No filler, profanity or speculative blame.

1. **Title:** visible symptom and distinguishing trigger
2. **Short description:** affected task, environment/build, role, starting state and relevant test object
3. **Steps:** usually 2–4 numbered actions from the ordinary entry, with visible labels, exact safe values and any checkpoint where paths diverge
4. **Expected:** specific outcome and basis
5. **Actual:** what happened, lasting result and consequence
6. **Where it diverges:** narrowest observed screen, request, event or verified code location
7. **Evidence:** matching ID/link, decisive artifact, attempts and limits. Name how the action was performed: manual, browser automation, API or recorded trace. “Through UI” alone does not distinguish a script from a person.

**Example:** “Pasting a new date shows 17 May, but reopening the order shows 10 May.” Not “Database loses edits.” Read the [worked card and handoff rules](references/handoff.md) for Russian style, evidence, GitLab links, tracker writes and existing issues.

For a retest comment, start with the result, then one short paragraph on the action and final state, followed by proof. If blocked before the target, name the stopping step and blocker, not “could not reproduce”.
