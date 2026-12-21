# LRN-08 De weekronde: een hele week klaarzetten

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor wie `per_week` heeft, maakt de server op vrijdag vanaf 16:00 de volgende week klaar, zodat op maandag de hele week open staat.
- **Stand in v1:** aan, als achtergrondtaak `learning-week` (soort `ai`, `achtergrond.mjs:39`), elke 30 minuten gekeken (`server.mjs:2234-2240`). Geen eigen flag; de AI-route kan de taak stilzetten (`achtergrond.mjs:341-344` in de toets daar) `[gecontroleerd]`.
- **Wie:** het systeem, als de eigenaar (`server.mjs:2235-2236`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** taak `learning-week` (`server.mjs:2234`); `weekRonde` (`learning/stof.mjs:549-564`); `weekPlan` (`learning/stof.mjs:349-367`).
- **Regels:**
  - Alleen op vrijdag vanaf 16:00 Nederlandse tijd; daarbuiten `niet_nu`, wat de taak als `buiten` meldt (`learning/stof.mjs:551`, `server.mjs:2237`).
  - Eén beurt per vrijdag: de dag staat in `instelling` onder `learning_weekbatch` (`learning/stof.mjs:552-554`).
  - `weekPlan`: elke routeweek krijgt één kalenderweek; een routeweek met al een stuk blijft in die week; alleen vrije werkdagen vanaf de start; hooguit twee kalenderweken vooruit (`learning/stof.mjs:349-367`).
  - Een persoon met dagen maar zonder één gemaakt stuk geeft de status `fout` met de laatste code (`learning/stof.mjs:557-563`).
  - `per_week` zet `learning.open_tot` op de zondag van de week: alle stukken van de week zijn vanaf maandag open (`migraties/1085-learning-per-week.sql:6-8`).
  - In de migratie staat `per_week` voor één persoon aan op e-mail (`migraties/1085-learning-per-week.sql:10`; namen niet overgenomen).
- **Gegevens:** schrijft `instelling` (`learning_weekbatch`), `learning.stuk`; leest `learning.profiel`.
- **Toets:** `learning/toets.mjs:328` (per week); `achtergrond.mjs:341-344` (de taak met de AI uit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('learning-week', ...)` | `server.mjs:2234` |
| `weekRonde`, `weekPlan` | `learning/stof.mjs:549`, `learning/stof.mjs:349` |
| `learning.open_tot` | `migraties/1085-learning-per-week.sql:7` |
