# VND-48 Voorbereid: de meetings van vandaag met documenten

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de zakelijke meetings van vandaag met hun voorbereidingsnotitie, de documenten die erbij horen en wat de eigenaar nog moet meenemen.
- **Stand in v1:** aan (`dag/routes.mjs:661-677`). Op het portaal toegestaan voor de eigenaar (`server.mjs:287`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:663`).
- **Schermen:** de Home van het portaal (`portaal/portaal.js:149`); Je dag (`app.js:3778`); de kopie voor onderweg (`app.js:5325`).
- **Routes, functie of taak:** `GET /api/meetingvoorbereiding` (`dag/routes.mjs:662`); `klaargezetBij` (`voorbereiding.mjs:165`).
- **Regels:**
  - Documenten: wat de ochtendronde in `meeting_klaar` vastlegde, plus een Klaargezet-PDF die bij de naam past (regel, geen AI) (`dag/routes.mjs:666-675`).
  - Een Klaargezet-PDF wordt onthouden op naam, niet op id (`voorbereiding.mjs:147`, `dag/routes.mjs:673`).
  - Geen dubbele links (`dag/routes.mjs:674`).
- **Gegevens:** leest `meeting_klaar`, `notitie`; de map `DZT_KLAARGEZET`.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/meetingvoorbereiding` | `dag/routes.mjs:662` |
