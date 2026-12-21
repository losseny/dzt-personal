# Notities: verschillen tussen documentatie en code

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:543-547`: de Notion-kopie loopt elke 2 minuten in productie; privé of verwijderd gaat naar de prullenbak | `syncNotionNotities` wordt door de server niet aangeroepen; het commentaar `server.mjs:2351` zegt dat de notitiekopie weg is (18 november 2026) |
| `CLAUDE.md:569` (Stemnotities): "dossier en Notion-kopie pakken hem op zoals elke notitie" | Alleen de dossierronde draait (`server.mjs:2325`); de Notion-kopie niet (`server.mjs:2351`) |
| `docs/onderzoek-offline.md:21`: Notion krijgt een kopie van gedeelde notities | Idem; niet aangeroepen |
| Commentaar `notion-notities.mjs:2-10` en `migraties/020-notities.sql:18-24`: de kopie naar Notion | De functie en kolommen bestaan; geen aanroep buiten `toets.mjs` |
| Commentaar `notitie-ai.mjs:6`: "De AI-check leest een notitie twee minuten na de laatste wijziging"; `migraties/1004-notitie-dynamisch.sql:4`: "de AI-check vanzelf na opslaan" | `notitieRonde` uit `notitie-ai.mjs` heeft geen aanroeper; `server.mjs:2324` en `notitie-dossier.mjs:7` zeggen dat de dossierronde haar vervangt |
| Scherm `app.js:2318` en `portaal/portaal.js:2354`: de tekst dat de AI twee minuten na het typen kijkt "of er nog iets onduidelijk is" en de vragen daar zet | De dossierronde zet open vragen in `dossier_item`, niet in `notitie_vraag` (`notitie-dossier.mjs:174`); `notitie_vraag` met bron `ai` schrijft alleen de AI-check (`notitie-ai.mjs:109`) |
| Scherm `app.js:2523` (Voorbereiden): "Wat je invult, gaat naar Notion. Uit je antwoorden stelt de AI daarna todo's voor (in de notitie); met een deadline komen ze vanzelf in Kleine to-do's." | Antwoorden gaan niet naar Notion (kopie niet aangeroepen); todo's in de notitie (`notitie_todo`) maakt alleen de AI-check, die niet draait |
| Scherm `app.js:2264`: "Notion volgt binnen enkele minuten" | Niet aangeroepen (zie hierboven) |
| Commentaar `portaal/portaal.js:2214`: "De AI-check, het dossier en de todo's doet de server zoals altijd." | De AI-check draait niet; het dossier wel |
| Commentaar `notitie-dossier.mjs:5` en `notitie-dossier.mjs:12-13`, `migraties/1007-klantdossier.sql:3` en `migraties/1007-klantdossier.sql:30`: Notion elk uur, samen met de dossierpagina van de klant | De server roept `dossierNaarNotion` aan zonder `vraag` (`server.mjs:2347`), dus zonder dossierpagina; `server.mjs:2344-2345` zegt dat de dossierpagina weg is |
| `migraties/1006-notitie-verwerken.sql:1-3`: "Op zijn klik op Verwerken: de tekst geordend ... een concept in zijn Gmail" | Geen route of knop Verwerken gevonden in `notities.mjs`; de kolommen `verwerk_gevraagd`, `verwerk_klaar`, `verwerk_uitkomst` worden in de gelezen code niet gebruikt; `notitie-dossier.mjs:7` zegt dat de dossierronde Verwerken vervangt |
| `migraties/1006-notitie-verwerken.sql:13`: `aan` leeg = zelf invullen | Het scherm zegt "adres niet gevonden, vul het zelf in" (`app.js:2469`), maar er is in deze module geen route om het adres in te vullen |
| Het scherm `app.js:2087`: de integratie heet "DZT Command (notities)"; `notion-notities.mjs:3`: "DZT Uren (notities)"; de kop op de pagina "Kopie uit DZT Uren" (`notion-notities.mjs:92`) | Twee namen voor dezelfde integratie in code en scherm |

Niet als verschil gevonden in de gelezen secties: versies, conflicten, de `uuid` van het toestel, `?sinds=`, privé voor het agent-account, de module per persoon uit en de MCP-tools komen op de gelezen punten overeen met de code (`CLAUDE.md:538-552`).
