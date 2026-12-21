# PRJ-49 Meetings bij een project

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de notities van een meeting vastleggen met onderwerp en datum. Per project en dag is er één meeting: een notitie in de notitiemodule (bij project en klant); stukken van dezelfde dag en afspraken uit Bespreken met klant komen daarin samen. Elk stuk gaat ook als projectnotitie de verwerking in (PRJ-46). De lijst toont de notities van dit project uit de notitiemodule, ook uit Wispr.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectnotitie.mjs:175`, `werk/projectnotitie.mjs:186`, `werk/projectnotitie.mjs:201`).
- **Wie:** `werk.gebruiken` en `notitie.schrijven`, nooit de agent (`werk/projectnotitie.mjs:175`, `werk/projectnotitie.mjs:186`, `werk/projectnotitie.mjs:201`). Privé-notities van een ander staan er niet in (`werk/projectnotitie.mjs:178`).
- **Schermen:** Werk, projectpagina, blok Meetings (alleen het team, `werk/scherm.js:2247`; `meetingsBlok`, `werk/scherm.js:3586-3618`); afspraken uit Bespreken met klant (PRJ-36).
- **Routes, functie of taak:** `GET /api/projectmeetings/:id` (`werk/projectnotitie.mjs:174-179`); `POST /api/projectmeetings/:id` (`werk/projectnotitie.mjs:185-198`); `POST /api/projectmeetings/:id/afspraak` (`werk/projectnotitie.mjs:200-215`); `meetingAanvullen` (`werk/projectnotitie.mjs:99-117`).
- **Regels:**
  - Onderwerp 1 tot 150, datum geldig, tekst 1 tot 20000; samen met de notities hooguit 50 per persoon per dag (`werk/projectnotitie.mjs:187-190`, `werk/projectnotitie.mjs:94`).
  - Een slot per project en dag (`werk/projectnotitie.mjs:102`). Is de bestaande meeting privé, dan begint er een nieuwe (`werk/projectnotitie.mjs:104`). Aanvullen bewaart de vorige versie in `notitie_versie`; een meeting is hooguit 100.000 tekens (`werk/projectnotitie.mjs:110-115`).
  - De projectnotitie krijgt de kop "Meeting <datum>: <onderwerp>" en de eerste 4000 tekens; het antwoord zegt `ingekort` (`werk/projectnotitie.mjs:192-197`).
  - Een afspraak: tekst 1 tot 4000, plek hooguit 100, de taak hoort bij dit project; hij komt in de meeting van vandaag onder "Overleg met de klant" (`werk/projectnotitie.mjs:202-211`).
  - De lijst: hooguit 50, tekst tot 20000 tekens, met of de notitie uit Wispr kwam (`werk/projectnotitie.mjs:176-178`).
  - Audit `projectmeeting.notities` en `projectmeeting.afspraak` (`werk/projectnotitie.mjs:195`, `werk/projectnotitie.mjs:212`).
- **Gegevens:** schrijft `notitie`, `notitie_versie`, `projectnotitie`, `audit_event`; leest `project`, `projectstap`, `gebruiker`, `wispr_meeting`.
- **Toets:** `werk/toets-projectdoc.mjs:461-483`; `werk/toets-offline.mjs:16`; `werk/toets-partner.mjs:165`.
- **Zekerheid:** `[gecontroleerd]`; wat de notitiemodule verder met de meeting doet (Notion-kopie, AI-check) is daar beschreven.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meetingAanvullen`, `'POST /api/projectmeetings/:id'`, `'…/afspraak'` | `werk/projectnotitie.mjs:99`, `werk/projectnotitie.mjs:185`, `werk/projectnotitie.mjs:200` |
| `meetingsBlok` | `werk/scherm.js:3586` |
