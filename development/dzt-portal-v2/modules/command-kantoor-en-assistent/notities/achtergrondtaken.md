# Notities: achtergrondtaken

**Module:** [Notities](notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `notitie-dossier` | ai | `30_000` | Zonder eigenaar of met de vlag `notitie.dossier` uit: `uit`. Anders `dossierRonde` (hooguit drie notities), een logregel per notitie en bij nieuwe todo's meteen `dossierNaarNotion` (alleen todo's). Een notitie met een fout geeft `mislukt` | `server.mjs:2325-2334`; soort `achtergrond.mjs:40`; [NOT-22](functionaliteiten/not-22-de-dossierronde-een-notitie-verwerken.md) |
| `dossier-notion` | regel | `3600e3` | `dossierNaarNotion` zonder `vraag`: stappen op Ja naar een projecttaak of Kleine to-do's, Klaar of Nee terug naar Kleine to-do's; geen dossierpagina | `server.mjs:2346-2350`; soort `achtergrond.mjs:45`; [NOT-26](functionaliteiten/not-26-stappen-naar-projecttaak-of-kleine-todos.md) |

Rondes in de module zonder taak in de server (alleen in `toets.mjs` aangeroepen):

| Functie | Wat hij zou doen | Vindplaats |
|---|---|---|
| `notitieRonde` | De AI-check (vragen en todo's) | `notitie-ai.mjs:87`; [NOT-17](functionaliteiten/not-17-de-ai-check-vragen-en-todos.md) |
| `syncNotionNotities` | De Notion-kopie van notities | `notion-notities.mjs:57`; [NOT-28](functionaliteiten/not-28-de-notion-kopie-van-notities.md) |
| het deel `if (vraag)` van `dossierNaarNotion` | De dossierpagina per klant | `notitie-dossier.mjs:332`; [NOT-27](functionaliteiten/not-27-de-dossierpagina-per-klant-in-notion.md) |

Hoe `elke` een taak draait, wacht en fouten telt, staat in de module Achtergrond en AI (`achtergrond.mjs`, niet gelezen). Het commentaar bij de taak zegt dat de vlag uit `uit` geeft en geen `ok`, zodat de reeks van mislukte modelaanroepen wordt gewist (`server.mjs:2327`).
