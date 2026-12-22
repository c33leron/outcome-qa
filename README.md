# Outcome QA

## Give your coding agent a senior QA playbook.

The booking screen said **Confirmed**. After a reload, there were two reservations. Both used the original date, not the one the customer picked.

A good QA engineer doesn't stop at the confirmation. They know what the product owes the user, what could go wrong, and which check is worth doing next. **Outcome QA gives your coding agent that way of working**: investigate the feature, follow the evidence, and hand back a result a teammate can act on.

Use it for **web apps, APIs, integrations, automated tests, AI features, and security boundaries**. Start with a ticket, a feature to explore, a failing test, or a fix to verify.

[Quickstart](#quickstart) · [What it does](#how-it-works) · [See the demo](docs/DEMO.md)

**Start with one request.** The [lead](skills/oq-lead/SKILL.md) owns the outcome, checks the relevant protection, asks a fresh user to try the task and challenges the conclusion before delivery. A [bug report](skills/oq-bug-report/references/handoff.md) should work for someone who never saw the chat. The full plugin can check a cumulative report against [the original plan and an earlier snapshot](docs/EVIDENCE.md#keep-the-first-failure-visible).

## Quickstart

Run this from the project you want to test:

```sh
npx skills add c33leron/outcome-qa
```

Select all ten skills for coordinated acceptance, or choose individual specialists for narrow work. Select your agent in the installer. It supports **Codex, Claude Code, Cursor, OpenCode, GitHub Copilot, Gemini CLI, Antigravity, Hermes Agent** and [more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). Requires Node.js 22.20+ and Git. Install is per project by default; add `-g` to install for your user.

Start a fresh session in your project. Give the agent a feature, its requirements, and the environment it may use:

> Test this booking flow against the acceptance criteria on staging. Focus on what could leave the customer with the wrong reservation. Show me what you actually checked, what broke, and how to reproduce it.

You don't need to write a QA prompt from scratch. [Other ways to install](docs/INSTALL.md): clone and copy, the optional full Codex or Claude Code plugin, or a Markdown playbook for assistants without skill discovery.

## How it works

**Work out what matters first.** Start with the acceptance criteria, the user's goal, and the current state. Read the linked criteria and designs that affect the outcome. If they conflict or leave a decision open, ask a specific question and continue checks with a clear expected result. Spend time on risks that can lose work, duplicate an action, corrupt data, or break a critical path—not on generating the longest checklist.

**Use the product like a person.** A customer edits a value after seeing the preview. Clicks twice when nothing happens. Loses the connection and returns. The agent starts with a normal journey and chooses which interruption, retry, or permission change makes sense for this feature.

**Let the result drive the next check.** A bad value on screen might come from the form, the API, or a downstream worker. The agent follows the relevant part of that path and checks the intended effect as well as what should stay unchanged. It can switch from browser exploration to a contract check or AI-quality investigation without treating every task as a full-stack audit.

**Hand back something useful.** Get a reproducible finding with expected vs. observed behavior, evidence, and the affected scope. A broken fixture is not a product bug. A missing credential is not a pass. For a claimed fix, return to the original reproduction and check what the repair might have broken nearby.

### What that changes in practice

| Situation | The follow-up that matters |
|---|---|
| A booking confirmation looks right. | After correcting the date and repeating the same submission, reload and check the reservation count and saved date. |
| An API responds `202 Accepted`. | Follow the job to its final state. Did the export complete, and can the user actually open the file? |
| An AI acknowledges a correction. | Compare the source facts, raw response, and final report. Did the correction make it through, and did unrelated facts survive? |
| A write from the wrong account returns `403`. | Read the record as its owner. The rejected request must not have changed it. |
| CI is green. | Try a known broken result. If the assertion never ran, green tells you nothing about the behavior it was meant to protect. |

In the [recorded booking demo](docs/DEMO.md), the same browser journey left **two reservations on the old date** in the faulty fixture and **one on the corrected date** in the healthy control. The demo includes captured browser states and independent API read-back.

| Faulty build: two bookings on the original date | Healthy control: one booking on the corrected date |
|---|---|
| ![Faulty booking lab after reload](evals/demo/buggy-03-reload-persisted-duplicate.png) | ![Healthy booking lab after reload](evals/demo/fixed-03-reload-persisted-single-booking.png) |

### Ten methods, one working record

| Task | Skill |
|---|---|
| Own feature acceptance, regression or a release decision | `oq-lead` |
| Try a task from the normal entry without a route hint | `oq-user-flow` |
| Write a reproducible defect or a short retest comment | `oq-bug-report` |
| Turn a requirement or contract into test cases | `oq-test-design` |
| Explore a feature, API, or end-to-end journey | `oq-explore` |
| Write, repair, or review automated tests | `oq-automation` |
| Check AI answers, corrections, and downstream effects | `oq-ai-quality` |
| Find false passes in assertions, judges, or gates | `oq-checker-audit` |
| Verify a fix against the original failure | `oq-retest` |
| Test access, sessions, inputs, and AI action boundaries | `oq-security-journeys` |

The lead delegates independent questions when the host permits it. The [first-use executor](docs/CODEX.md#check-whether-a-new-user-can-find-the-result) gets a goal, not a walkthrough. A separate reviewer challenges the evidence, including missing attempts and steps that require a guess. A host without those roles can use general workers. Without delegation, the agent performs the checks itself and reports that limitation. This is a simulated walkthrough, not research with real people.

Direct specialists keep the requested scope. Designing cases does not run them. Writing a ticket does not post it. Automation starts by checking what the suite already proves, not by manufacturing failures in the app. The one-command install copies the skills, not the native roles, tools, browser or development fixtures.

[Verification](docs/VERIFICATION.md) · [Support](SUPPORT.md) · [MIT License](LICENSE) · [Third-party notices](THIRD_PARTY_NOTICES.md)
