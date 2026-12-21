# NOT-18 Een todo-voorstel uit de AI-check: Ja of Nee

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een todo uit de AI-check kiest de eigenaar Ja (de todo gaat naar Kleine to-do's) of Nee (de todo verdwijnt).
- **Stand in v1:** aan als route; de todo's ontstaan alleen in de AI-check, die niet wordt aangeroepen (zie [NOT-17](not-17-de-ai-check-vragen-en-todos.md)). `[gecontroleerd]`
- **Wie:** alleen de eigenaar met `notitie.schrijven` (`notities.mjs:167-168`); de notitie moet zichtbaar zijn (`notities.mjs:170`).
- **Schermen:** Command, kaart "Todo's uit deze notitie" met "Ja, in Kleine to-do's" en Nee (`notitieTodoKaart`, `app.js:2476-2491`); portaal (`todoBlok`, `portaal/portaal.js:2403-2410`).
- **Routes, functie of taak:** `POST /api/notities/:id/todo` (`notities.mjs:166-182`); `todoNaarNotion` (`notitie-ai.mjs:71-81`), die `maakGesprekTodo` aanroept (`mail/notion-todo.mjs:128`).
- **Regels:** `besluit` is `ja` of `nee` en `todo_id` een id (`notities.mjs:169`). Een privé-notitie maakt geen todo (`notities.mjs:171`). Alleen een todo met stand `voorstel`, `schaduw`, `nieuw` of `fout`; anders 404 (`notities.mjs:172-173`). Nee zet de stand op `nee` zonder audit (`notities.mjs:174`). Ja: zonder Kleine to-do's 503 (`notities.mjs:175`); de stand `gemaakt` of `fout` wordt op een eigen verbinding geschreven zodat hij een terugdraaien overleeft (`notities.mjs:176-178`, `notitie-ai.mjs:75`, `notitie-ai.mjs:78`). De todo krijgt de markering `notitie:<id>` en een link naar de notitie (`notitie-ai.mjs:73`, `notitie-ai.mjs:64-65`). Audit `notitie.todo` (`notities.mjs:179`); bij een fout 502 (`notities.mjs:180`).
- **Gegevens:** leest en schrijft `notitie_todo`; via `maakTodoNotion` de tabel `todo` of Notion, afhankelijk van de vlag `todo.postgres` (`server.mjs:1720-1721`, `mail/todo-db.mjs:4-7`).
- **Toets:** `toets.mjs:2366` (kop: "Een todo-voorstel: alleen de eigenaar beslist; Nee haalt hem weg").
- **Zekerheid:** `[gecontroleerd]`; `maakGesprekTodo` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notities/:id/todo'`, `todoNaarNotion`, `nextAction` | `notities.mjs:166`, `notitie-ai.mjs:71`, `notitie-ai.mjs:64` |
| `notitieTodoKaart`, `todoBlok` | `app.js:2476`, `portaal/portaal.js:2403` |
