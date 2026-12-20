# Geheimen en koppelingen: verschillen tussen documentatie en code

**Module:** [Geheimen en koppelingen](geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie of het commentaar zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:341`: `koppeling.mjs` leest Klanten, Projecten en Pipeline uit Notion | De route leest alleen `klant` en `project`; `deal` is uitgefilterd (`koppeling.mjs:100`). `CLAUDE.md:1992-1994` zegt zelf dat de Pipeline niet meer wordt gelezen |
| De foutmelding in `koppeling.mjs:97-98` zegt Klanten, Projecten en Pipeline met de integratie te delen | De route leest de Pipeline niet (`koppeling.mjs:100`). Het script `sleutel-notion.mjs:19-26` leest wel alle drie de bronnen en bewaart niets als één ervan mislukt |
| Het scherm meldt na het lezen ook het aantal deals (`app.js:3037`) | Het antwoord heeft geen `gelezen.deal` (`koppeling.mjs:100`, `koppeling.mjs:108`; `toets.mjs:1495` verwacht alleen `klant` en `project`) |
| Het scherm zegt: Notion is de bron voor klanten, projecten en sales (`app.js:3054`) | Met `crm.postgres` aan komen Klanten en Projecten uit PostgreSQL (`koppeling.mjs:2-3`, `koppeling.mjs:44`, `koppeling.mjs:95`); de kansen komen uit de tabel `deal` (`koppeling.mjs:159-163`) |
| `koppeling.mjs:109`: `if (type === 'deal') continue` | Wordt niet bereikt: `deal` zit niet in wat er gelezen is (`koppeling.mjs:100`) |
| `CLAUDE.md:154`: `koppeling.beheer` bij de rol admin | Ook de rol techlead krijgt het recht (`migraties/1560-techlead-rechten.sql:14`) |
| `CLAUDE.md:66`: zeven geheimen in de store | De code gebruikt meer namen (zie [gegevens](gegevens.md)), onder andere `notion-schrijven` (`notion-notities.mjs:18`), `openai` (`sleutel-openai.mjs:15`) en `routes-api` (`vertrekadres.mjs:16`) |
| `geheimen.mjs:10`: een andere store zou dezelfde drie functies moeten hebben | De store heeft vijf functies naar buiten (`geheimen.mjs:39`, `geheimen.mjs:59`, `geheimen.mjs:77`, `geheimen.mjs:79`, `geheimen.mjs:82`) |
| `drive.mjs:3`: scope `drive.file` en niets anders | `meldAan` neemt elke scope aan (`drive.mjs:27`); scripts vragen `drive.readonly` (`sleutel-drive-lezen.mjs:13`) en `drive` (`sleutel-drive-amex.mjs:14`, `sleutel-drive-docmap.mjs:13`). Het commentaar bij `meldAan` noemt alleen de agenda als ander gebruik (`drive.mjs:26`) |
| `sleutel-notion.mjs:30`: daarna naar Beheer › Koppelingen | Het tabblad staat onder Instellingen (`app.js:3130`); het oude adres stuurt door (`app.js:386-388`) |
| `docs/fase-0b-opdracht.md:39`: een veld voor het id van het Notion-project en de Notion-klant, met de hand te koppelen; automatische sync valt erbuiten | Er is automatisch koppelen op unieke naam (`koppeling.mjs:115-119`); het besluit daarvoor staat in `docs/oplevering-0b.md:7` |

Niet als verschil gevonden in de gelezen secties: de bewaarregel van de back-ups op Drive (`CLAUDE.md:178-179` tegenover `drive.mjs:161`), de drie sleutelcommando's in `CLAUDE.md:111-112` en de eis van 16 tekens voor de wachtwoordzin.
