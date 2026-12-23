# Notion-sleutels intrekken: wat er in de code van DZT Uren nog aan vastzit

- **Stand:** 23 december 2026. Gelezen in de lokale kopie van `dzt-portal`, commit `7df1504b` (20 december 2026). De server (`C:\dzt-uren`) kan verder
  zijn; de stand van de schakelaars in productie is niet nagekeken [onbekend].
- **Aanleiding:** Dennie, 19 december 2026 ([mail](../../intern/tools/mail/2026-12-19-notion-en-abonnementen-opzeggen-dennie.md)): *"kun je in de code van
  DZT Uren nalopen of er nog iets aan een Notion-sleutel vastzit? De ketencode vraagt nog een sleutel in de configuratie"*.
- **Besluit van Losseny (23 december 2026):** optie b: Dennie melden wat er gevonden is; aanpassen, uitrollen en de sleutels intrekken samen na
  5 januari 2027. Reden: het portaal draait op de pc van Dennie onder zijn account, de geheimen zijn aan dat account gebonden, en geheimen zijn volgens
  `docs/handboek/uitrollen.md` ("Wat je nooit doet") een besluit van Dennie.
- **Opgezocht door:** een verkenner (Claude), alleen lezen. Geen sleutels overgenomen.

## Waar de sleutels staan

Drie geheimen in de DPAPI-store (`geheimen.mjs`), niet in `config.json`: `uren-notion-lezen` (`sleutel-notion.mjs`), `uren-notion-cc` (Command
Center), `uren-notion-schrijven` (`sleutel-notion-schrijven.mjs`). Bij de start (`server.mjs:1744-1762`) leest de server ze met `.catch(() => null)`;
de server start dus ook zonder.

## Wat breekt als je ze nu intrekt

1. **De ketencode eist een sleutel**: `ketens/schrijf.mjs` (69-70, 116-117, 188, 201, 232; 409 "Nog geen Notion-sleutel"), `ketens/mailsync.mjs`
   (116, 208, 235), `ketens/routes.mjs` (29, 74, 121). Werkt alleen zonder sleutel als `ketens.postgres` aanstaat bij de start: dan krijgt de code de
   plaatshouder `'in-postgres'` (`server.mjs:1760-1762`).
2. **Offboarding** (`offboarding/routes.mjs:30, 101, 109`, ronde elk uur, `server.mjs:2311`): leest en schrijft een Notion-pagina, zonder schakelaar.
3. **Werk-spiegel** (`werk/spiegel.mjs:224, 360`, `server.mjs:2086`): koppelt elke dag Linear-projecten aan DZT-projecten via Notion.
4. **To-do-paden** (`mail/todo-db.mjs:75, 98, 105`): wat niet in de tabel `todo` staat, gaat door naar Notion (planblok, doorzetten, dossier,
   mail-Klaar).
5. **Script** `scripts/mail.mjs:109`: een mailbeleid aanzetten stopt zonder `notion-cc`. Ook `scripts/ketens.mjs:24, 39`.
6. **Projecttaken en Opvolgen**: alleen als `projecttaken.notion` of `cc.opvolgen` aanstaat (standaard uit).

Onschuldig: de kolommen met `notion_id` en `notion_deal_id` in de database (alleen verwijzingen).

## Wat er moet veranderen, daarna pas intrekken

1. De sleuteleis uit de ketencode; `maakKetenHaal` (`ketens/ketens-db.mjs:33`) niet meer laten doorgaan naar Notion.
2. In `maakTodoNotion` geen terugval naar Notion; `notionCc` niet meer lezen (`server.mjs:1744-1746`).
3. Offboarding uitzetten of naar PostgreSQL.
4. `koppelViaNotion` uit de werk-spiegel, of met `db` aanroepen.
5. `projecttaken.notion` uit laten; `cc.opvolgen` nakijken.
6. Sleutelbeheer opruimen: `scripts/mail.mjs`, `scripts/opvolgen.mjs`, de routes `/api/notionnotities`, ongebruikte imports (`server.mjs:52/62/996`),
   de terugval in `koppeling.mjs:96-98` en `klanten/routes.mjs:70`, `sleutel-notion*.mjs`.
7. De schakelaars `ketens.postgres`, `crm.postgres` en `todo.postgres` vastzetten op aan.
8. De drie geheimen uit de DPAPI-store halen.
9. `CLAUDE.md` bijwerken (regels 66, 111, 543-547 noemen Notion nog als actief).
10. De toetsen `ketens/toets.mjs` en `ketens/toets-db.mjs` aanpassen.

Eerst op de server nakijken: welke commit draait er, en hoe staan `ketens.postgres`, `crm.postgres`, `todo.postgres`, `projecttaken.notion` en
`cc.opvolgen`. Uitrollen volgens `docs/handboek/uitrollen.md` (herstarten om 08:00, 12:30 of 18:00).
