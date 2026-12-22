<!-- outcome-qa:generated source=shared/human-data.md sha256=c1a2d2e07eadb962109e16e1e028903a63caae21e5c1c6db30913dbcab0cbe9e -->
# Write what the person would actually enter

Start with one believable situation: who is doing what, why now, and what is already true? Draft the text in that person's language and register. Read the fields together as the recipient would. If the title, reply or description explains *the test* rather than the person's work, rewrite it before entry. Use fictional people and controlled accounts, never copied customer records.

Choose a person by state (first visit, existing history, expired session, stale draft), not stereotypes. Keep the scenario stable across the form, conversation, attachment and read-back. Resolve relative dates against the test clock, business timezone and allowed hours. Pick a valid baseline first; vary one meaningful condition without making unrelated fields invalid.

## Examples of connected inputs, not a phrase bank

- **Hiring:** vacancy «Координатор доставок в вечернюю смену», schedule 16:00–23:00. Ask «Курьер опаздывает на час, а магазин скоро закрывается. Что будете делать?» A candidate might answer «Сначала уточню у магазина, до скольких примут заказ. Если не успеем, поищу курьера поближе и предупрежу клиента». Check the response stays with that question and candidate. Don't invent a past employer or qualification in the expected summary.
- **Scheduling bot:** an existing Tuesday appointment at 14:00 and another on Friday. «Можно перенести вторничную запись на четверг? Время то же». If Thursday is unavailable, respond to the actual options. Check which booking changed, the agreed time and the untouched Friday appointment.
- **Team workspace:** draft “West entrance delivery” with “Please call the front desk when you arrive. The side gate closes at six.” Edit only the entrance or recipient when investigating a stale edit; the other details make an unintended overwrite visible.

Use the product's actual vocabulary and fresh details appropriate to the task. For a natural exchange, react to what was said, allow a pause, correction or clarification when plausible. Don't narrate automation, repeat canned answers, or paste the internal scenario ID into a title, question, answer or chat.

## Keep ownership outside the story

Track actor, tenant, run/worker key, object ID and restoration values in fixture metadata or a private ledger. Prefer an isolated workspace. Where visible labeling is required, use the approved badge or a short suffix like «(тест)» on a container; don't hide test activity or pollute every field. Use approved sandbox recipients, numbers and payment sinks only; `dispatch@example.test` illustrates a non-delivery address, not a working inbox. Reopen by stable ID, not the label. Restore only owned changes within scope and verify cleanup by independent read-back.

## Choose edges by the rule at risk

| Risk | Useful variation | Check |
| --- | --- | --- |
| Editing / paste | Correct a typo, paste a nonbreaking space or a multiline note | Only intended fields change; inspect documented trimming |
| Contact format | Paste a formatted sandbox number, then edit the country prefix | Confirm recipient identity and stored formatting against the rule without sending a real message |
| Names / locale | O'Reilly, Jean-Luc, 张伟, Arabic text in an RTL layout | Input, search, storage, display and controls follow the supported locale |
| Unicode / length | `José` vs `Jose\u0301`, an emoji, limit−1 / limit / limit+1 in the specified unit | Check the normalization and counting contract, not visual similarity |
| Invisible characters | Explicit escaped `\u200B`, `\u200E` or `\u202E` in a dedicated fixture | Show escaped values in evidence; compare stored identity and rendering |
| API presence | Omitted, `null`, `""`, `0`, `false` | Preserve distinct contractual meanings |
| Calendar / amounts | Local midnight, corrected date, 10001 minor units | Use the specified timezone and rounding rule |

These are options, not a mandatory matrix. Keep deliberately malformed values in a named boundary case, separate from the ordinary journey.
