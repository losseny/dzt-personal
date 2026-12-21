# VND-37 De meetingkaart en de keuze vooraf

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** tijdens een zakelijke afspraak een kaart met wie erbij zit (voornaam en organisatie), de link van de call en de klantbriefing. Vooraf kiest de eigenaar per afspraak opnemen of zelf notities maken. De zakelijke afspraken van vandaag gaan ook naar de notities van het Kantoor.
- **Stand in v1:** aan (`dag/routes.mjs:544-577`, `dag/routes.mjs:692-703`).
- **Wie:** alleen de eigenaar.
- **Schermen:** het startscherm (`app.js:7297`); het Kantoor leest `GET /api/meeting` via `intern` (module kantoor-motor, `dag/routes.mjs:688-691`).
- **Routes, functie of taak:** `GET /api/meeting` (`dag/routes.mjs:692`); `POST /api/meeting { id, keuze }` (`dag/routes.mjs:697`); `meetingNu` (`dag/routes.mjs:563`); `deelnemersVan`, `meetingLink` (`vandaag/moment.mjs:286`, `vandaag/moment.mjs:274`).
- **Regels:**
  - De kaart alleen als het moment `meeting` is (`dag/routes.mjs:564-566`, `vandaag/moment.mjs:241-242`).
  - Wie: niet de eigenaar zelf, geen zaal, geen afmelding; DZT als "collega"; de organisatie op het maildomein of de klant; wie nog niet reageerde apart (`vandaag/moment.mjs:280-306`).
  - De link uit `conferenceData`, `hangoutLink` of een Teams-link in de beschrijving; alleen voor het eigen scherm (`vandaag/moment.mjs:269-278`).
  - Keuze: `opnemen` of `zelf`, id hooguit 300 tekens, alleen een zakelijke afspraak van vandaag (`dag/routes.mjs:699-700`).
  - De keuze staat alleen in het geheugen van de server, alleen voor vandaag (`dag/routes.mjs:544-550`, `dag/routes.mjs:701`).
  - `GET /api/meeting`: `null` als de agenda niet gelezen is (`dag/routes.mjs:553-554`).
- **Gegevens:** geen tabel.
- **Toets:** `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keuzes`, `afspraken`, `meetingNu` | `dag/routes.mjs:549-577` |
| `meetingLink`, `deelnemersVan` | `vandaag/moment.mjs:274`, `vandaag/moment.mjs:286` |
