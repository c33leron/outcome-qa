# A defect report another person can use

Use **oq-bug-report** when available for the final card or retest comment. Give it the basis, verified path, comparable attempts and matching artifacts. If Explore is installed alone, use the same structure below. One defect per card. Drafting alone does not authorize tests, tracker edits or publication.

## Find the steps before writing them

1. **Separate discovery from reproduction.** Pin down the failing action, the first wrong result and its consequence. Work backwards: can an ordinary user reach the same state from a saved link, an existing role or a common retry? Try removing one dependency at a time. A second device, role change, scripted timing or API setup belongs in the main steps only if needed for that path. Do not lose a real multi-user or intermittent case to make the report shorter.
2. **Replay the draft, not your memory.** During authorized testing, start from the stated account and session state. Follow only the numbered instructions with the visible controls; check the same failure and final state. A script can keep a window focused while a person switches away. If the screen or available action differs, find the first divergence. Compare a close control (for example reversing the order of sign-in and opening a link). Keep only observed distinctions, not inferred causes.
3. **Choose the easiest confirmed route.** Keep key conditions inline, not buried in logs. If a shorter path only looks similar, label it separately; it does not prove the same cause or replace original retest coverage. If no reliable manual replay is available, report the actual channel, frequency, evidence and limitation. Never turn a hypothesis into instructions, discard an intermittent failure or repeat costly, unsafe or irreversible actions just to simplify a report.

## The card

Write in the reader's language, in the requested tracker style. Keep the report professional and separate from chat. Don't make the reader reconstruct the steps from logs.

1. **Title:** visible symptom with the distinguishing trigger
2. **Short description:** affected task, environment/build, role, starting state and test object
3. **Steps:** usually 2–4 numbered actions from the ordinary entry with actual labels, safe values and any checkpoint where paths diverge
4. **Expected:** specific outcome and basis
5. **Actual:** observable result, lasting effect and consequence
6. **Where it diverges:** first observed wrong screen, event, request or verified code reference
7. **Evidence:** same object ID/link, channel, decisive artifact and relevant limitations

**Illustrative example, not a live finding:** “Home opens the sign-in form for a signed-in viewer.”

1. In a signed-out window, open `https://app.example.test/docs/42/edit` **before signing in**.
2. Sign in as a viewer. The app returns to the editor and shows “Access denied”.
3. Without refreshing, click “Home”.

**Expected:** the dashboard opens. **Actual:** the sign-in form appears. Refresh it without typing anything: the same viewer's dashboard opens. This shows a wrong destination, not a proven logout.

**Control:** signing in first and then opening the link works. No need to revoke access mid-session for this example. In a real report, supply the usable link and proof from the stated route.

## Proof, not an investigation diary

Match the exact actor, environment, object and attempt. Give the relevant timestamp, clean screenshot, audio interval or sanitized request and final read-back. If an order shows the pasted date but the request already contains the old date, report that discrepancy rather than blaming storage. Link a verified source line at a pinned revision when useful; distinguish inspected code from the deployed build. No secrets, personal data or inaccessible links.

Keep setup, controls, comparable failures/attempts, changed conditions, unresolved side effects and verified cleanup in the test record. Surface anything needed to reproduce or judge impact. A later success does not erase the earlier failure.

## Retest comment on an existing issue

Don't repeat the full report. Start with the outcome on the tested build and conditions, then give the action and observed end result in one short paragraph. Attach the direct entity link and decisive evidence, including a clean screenshot for a visible defect when available. If the original step wasn't reached, name that step and link the blocking issue when known; don't call it a non-reproduction. Comment on the existing issue for the same symptom and causal conditions. Before an authorized write, check duplicates and resolve priority, assignee and active sprint from current tracker rules or explicit instructions. Severity is observed impact, not scheduling priority. Reopen the returned ID and verify fields, links and attachment access. Preserve prior replies and attachments. A comment does not imply a status change.
