# The handoff has to work without the chat

Use the project's labels and the reader's language. In Russian, prefer concrete actions, familiar words and the actual UI labels. In Russian tracker prose use е instead of ё unless quoting interface text, data or a name. Keep short lines free of trailing periods, long dashes and chat banter. Put tracker properties in their fields, not in every title.

## Illustrative card, not a live finding

**Название:** После вставки новой даты доставки в заказе остается старая дата

**Описание:** Тестовый стенд, сборка 418. Покупатель может изменить дату доставки заказа №42. Сейчас выбрано 10 мая 2031 года, 17 мая доступно

**Шаги:**

1. В «Моих заказах» открыть заказ №42 и нажать «Изменить доставку»
2. В поле «Дата» выделить старое значение и вставить из буфера `17.05.2031`. Убедиться, что в поле видно 17 мая
3. Нажать «Сохранить», дождаться надписи «Изменения сохранены» и снова открыть заказ №42 из списка

**Ожидаемый результат:** В заказе указано 17 мая. По AC-7 заказ должен сохранить дату, которую покупатель видит при отправке

**Фактический результат:** В заказе по-прежнему 10 мая. Покупатель видит подтверждение, хотя доставка не перенесена

**Где проблема:** Уже в запросе на сохранение уходит старая дата

**Доказательства:** Заказ №42, ручная проверка в Chrome. При вставке ошибка повторилась 2 раза из 2. При вводе с клавиатуры сохранилось 17 мая. Для повтора в заказе снова выставлено 10 мая. В записи с 00:08 до 00:19 видно поле и повторное открытие заказа. В запросе `PATCH /orders/42` передано `deliveryDate: "2031-05-10"`

In a real card attach the actual clip or link, never these fictional identifiers. This comparison localizes the mismatch before the response, not the responsible function. A new date displayed before closing and an old one after reopening do not alone prove what was stored.

## Choose proof that settles the question

- **Visible failure:** attach a clean screenshot or short sequence. Preserve the affected state, including hover. Check the saved artifact; recapture without automation overlays or unrelated personal details rather than repainting the UI. For sound, provide the relevant audio interval, not just a transcript.
- **State or API:** pair the action with the final read of the same object. Include the environment, relevant tenant/role, timestamp or trace ID and just the decisive sanitized fields. For an API-only route, give the tested preconditions, method, path, safe input and observable result, not invented clicks. For a driver-operated browser say “Автоматически через интерфейс в Chromium, 2 из 2”. Count comparable attempts that reached the observation, not setup runs, different controls or an assumption of human replay. If a link expired or cleanup removed the fixture, say how to obtain equivalent conditions or which step remains unverified.
- **Code:** check the repository, revision, file and line range. Prefer a verified GitLab permalink like `…/-/blob/<commit>/<path>#L42-47`. If deployment is unknown, identify the inspected revision as a lead, not proof of the running code. A relevant line alone does not establish cause. If unavailable, keep the observed boundary instead of guessing.
- Use only shareable links accessible to the intended audience. Exclude credentials, session links, personal data and private local paths. If proof cannot be shared, give the safe observation and the limitation. Never claim an attachment that is not there.

## Tracker handoff

For an authorized write, verify workspace, project, audience, issue identity and duplicates by symptom, trigger and object state before creating anything. Keep sensitive defects in the approved restricted channel. For the same defect, use the existing thread within the agreed scope. Keep independent failures separate. Respect any agreed final batch.

Read current tracker fields and project rules. For a batch, distinguish the assigned QA from the developer, author and reporter. Match the requested scope by stable IDs before writing. Set type, priority, assignee and active sprint when requested or required and supported by the evidence or routing rule; do not guess an owner from a commit. Severity is demonstrated impact, priority is scheduling. If a required decision is missing, keep the draft and identify that decision. Preserve existing context, attachments and replies. After a timeout, check for a completed write before retrying. Reopen the returned ID and check text, properties, links and attachment access. Report partial success separately.

**Existing issue example:** «Ретест заблокирован на сборке 419. Открыл заказ №42, но форма изменения доставки не загрузилась. До вставки даты не дошел. Блокер: ORD-83». Include the real links and matching evidence when available. A blocked attempt does not erase the earlier failure or establish a fix.
