# VND-27 Het scherm Je dag

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een overzicht in kaarten: Nu (de momentkaart), Mijn dag (tijdlijn), Niet vergeten, Deadlines, Team en Lopende zaken. Alleen lezen; een tik opent het bestaande detail.
- **Stand in v1:** doorgestuurd. Op het portaal gaat `#dagbeeld` naar `/` (`app.js:117`). Het scherm zegt zelf dat het op 19 december 2026 verdwijnt (`app.js:3631-3634`, `app.js:382`); op het meetpunt staat het nog in de code (`app.js:3628`).
- **Wie:** de eigenaar.
- **Schermen:** `#dagbeeld` (`app.js:3628`).
- **Routes, functie of taak:** `GET /api/moment`, `GET /api/dag`, `GET /api/open`, `GET /api/overzicht` (`app.js:3636`), `GET /api/dagtitels` (`app.js:3641`), `GET /api/meetingvoorbereiding` (`app.js:3778`).
- **Regels:**
  - Koud geopend met een leeg plan: één keer opnieuw na 1,5 seconde (`app.js:3637-3638`).
  - Privé met titel alleen in de tijdlijn (`app.js:3545-3546`, `app.js:3669`).
- **Gegevens:** geen.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels `app.js:3500-3650`; de rest van het scherm niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonDagbeeld`, `ovBol`, `relTijd` | `app.js:3540-3852` |
