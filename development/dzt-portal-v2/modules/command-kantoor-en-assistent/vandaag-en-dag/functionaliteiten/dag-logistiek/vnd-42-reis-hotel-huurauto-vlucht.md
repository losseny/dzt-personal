# VND-42 Reis: hotel, huurauto en vlucht

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** boekingen op naam van de eigenaar uit zijn mail en agenda (hotel, huurauto, vlucht) die een periode raken, met een link naar de instapkaart of voucher. Reisinformatie is privé.
- **Stand in v1:** aan (`dag/routes.mjs:724-755`, `dag/reis.mjs:1-13`).
- **Wie:** alleen de eigenaar (`dag/routes.mjs:731`).
- **Schermen:** het startscherm op een vrije dag en de avond ervoor (`app.js:6978`, `app.js:6991`); de opening van Chief (`jedag.js:191-192`).
- **Routes, functie of taak:** `GET /api/reis?van=&tot=` (`dag/routes.mjs:730`); `reisUit` (`dag/reis.mjs:298`), `herken` (`dag/reis.mjs:216`), `uitAgenda` (`dag/reis.mjs:245`), `REIS_SQL` (`dag/routes.mjs:104`).
- **Regels:**
  - Standaard vandaag tot 14 dagen verder, hooguit 62 dagen (`dag/routes.mjs:732-733`).
  - Alleen inkomende mail in de eigen mailbox, niet in spam of prullenbak, de laatste 180 dagen, hooguit 400, met een onderwerp of afzender die op een boeking lijkt (`dag/routes.mjs:99-111`, `dag/routes.mjs:151-153`).
  - Alleen boekingen op zijn naam: een naamveld met voor- en achternaam, of zijn volle naam en die van geen collega (`dag/reis.mjs:5-7`, `dag/routes.mjs:738-741`).
  - Drie vaste lezers, geen model (`dag/reis.mjs:9-10`).
  - Nooit naar een model, het team of een log; niet in de kopie op het toestel (`dag/routes.mjs:726-727`, `app.js:5090`).
  - Antwoord met `prive: true` (`dag/routes.mjs:754`); bewaard 5 minuten (`dag/routes.mjs:52`).
- **Gegevens:** leest `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users`, `gebruiker`.
- **Toets:** `dag/toets-reis.mjs:13`, `dag/toets-reis.mjs:124`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/reis`, `REIS_SQL`, `REIS_ONDERWERP`, `REIS_AFZENDER` | `dag/routes.mjs:730`, `dag/routes.mjs:104-153` |
| `herken`, `uitAgenda`, `reisUit`, `lijktReis` | `dag/reis.mjs:162-323` |
