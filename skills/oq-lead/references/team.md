# Who can change the decision?

## One record, not one document per agent

Keep a short line in the existing plan or conversation. For small tasks a sentence suffices.

> Outcome ID + rule → role, ordinary entry, build → object, action, expected effect and protected neighbor → evidence by attempt → decision / next distinguishing check

Before a run, distinguish real dependencies from stubs and check which tests the actual command selects. While running, append new observations against their IDs. Keep records for first failures, hidden skips, interrupted attempts and changed conditions. On resume, recover open obligations and uncertain writes **before** replay. A passing subset or a reviewer’s opinion never replaces earlier evidence.

For each decision use the responsible method once. The lead or its assigned executor reads the verified entrypoint. Resolve through the current catalogue or verified same-package siblings. Do not have every worker load the entire set.

| Trigger | Hand off | Bring back |
|---|---|---|
| Broad acceptance / interacting rules | oq-test-design | Distinct costly mistakes, missing transitions, discriminating controls, not a case quota |
| Actual UI, API or integration behavior | oq-explore | User cue vs terminal effect on the same record; plausible retry, recovery and neighbor |
| Every product check | oq-security-journeys | Who may see or change what, the permitted action that still works, evidence and uncovered boundaries |
| Generated meaning, conversation or media | oq-ai-quality | Source vs actual content received, corrections, attribution and lasting effect; listen for speech properties |
| Suite selection, failing runner, worthwhile regression | oq-automation | Real command, layer, dependencies, assertions, coverage and existing gaps; no unsolicited test edits |
| Automated verdict carrying a critical decision | oq-checker-audit | Did the right assertion run on the right evidence? Use existing contrasting examples where available |
| Claimed fix | oq-retest | Original trigger on equivalent conditions on the new build plus legitimate neighbor, not a workaround |
| End of every product acceptance | oq-user-flow | First choice, friction, recovery, recognition and ability to use the result again as the actual recipient |
| Defect handoff, including a recurrence | oq-bug-report | One replayable card per independent failure or a short comment, with decisive proof and unresolved limits |

## Use the host, not a simulated conversation

If permitted and available, **start** the workers. In Codex use the host's agent tool with no inherited conversation (e.g. `fork_turns="none"` when supported) for independent work. In Claude use the corresponding agent facility. Pass a short brief, not the entire investigation. If a named role isn't registered, use a capable general worker under the same constraints. Do not install roles or switch models on your own. A second opinion needs a different question or evidence, not a vote.

- **Product executor:** give one separable decision, verified method path/instructions, rule, permitted environment, actor, owned fixture, stop condition and cleanup owner. Ask for actions and raw observations with IDs, not just PASS. Isolate records, sessions and downstream state. Serialize shared writes. Keep doing independent work.
- **Fresh user:** follow oq-user-flow. Give the goal, constraints and ordinary entrance, not the destination or bug. When repeats cost money, notify someone or change a shared record, assign the single action to one executor and reuse its observation. A clean user never gets the reproduction card.
- **Independent challenge before closing:** use `oq-evidence-reviewer` (Claude: `qa-evidence-reviewer`) for acceptance or findings; `oq-test-reviewer` / `qa-test-reviewer` for substantive tests. Give the actual contract, original inventory, attempts, relevant screenshots or raw excerpts, and proposed card or verdict. Ask “Which promise is untested? Which failure vanished? Where would a reader have to guess? Which alternative would change the verdict?” Include positive as well as negative claims. Supply relevant code to test reviewers. Context-only review is not execution.
- **No worker or capacity:** serialize, reuse a completed independent return, or perform a separate self-check against the raw record. State the actual limitation. Never claim independence for a self-review, inherited route or a failed spawn.

Join before cleanup. For each disagreement identify the smallest action that would separate the explanations. Run it within scope or record the exact blocker. Keep a supported defect even if a different requirement is unclear. Retract a misclassification explicitly with the evidence that disproved it. A changed build, fixture, role, channel or order is a new condition, not a rebuttal.

## Close without making the user ask again

Compare the original inventory **and all new findings** to the final draft. Preserve FAIL alongside gaps. Distinguish blocked (dependency), not run, inconclusive and observed friction. Confirm any required run count on the right build. When a full-plugin structured run exists, check the separate plan and any prior same-run snapshot with `python3 scripts/qa_result.py check final.json --plan plan.json --previous first.json` from the plugin root. This checks record continuity, not truth. Otherwise compare directly. Finish after all reachable checks and high-value challenges, not after a random number of loops or bugs.
