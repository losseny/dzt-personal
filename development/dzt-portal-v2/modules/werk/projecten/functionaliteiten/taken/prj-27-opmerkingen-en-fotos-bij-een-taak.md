# PRJ-27 Opmerkingen en foto's bij een taak

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** opmerkingen bij een taak lezen en plaatsen, met foto's erbij; een @naam meldt een collega; met "Ook voor de klant" leest de klant de opmerking bij dat punt in Mijn DZT. Wijzigen of wissen van een opmerking bestaat niet.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:238`); "Ook voor de klant" alleen met de vlag `klantportaal` (beginwaarde false, `migraties/1189-klantportaal.sql:72`; `werk/projecten.mjs:1003`).
- **Wie:** het team, wie de taak op zijn naam heeft, of een partner van het project (`magStap`, `werk/projecten.mjs:237-242`; `server.mjs:336`, `server.mjs:342`). Voor de klant: alleen het team (`werk/projecten.mjs:1003`).
- **Schermen:** Werk, taakvenster, Opmerkingen (`opmerkingenBlok`, `werk/scherm.js:4306-4330`); het vinkje Ook voor de klant alleen als de klant accounts in Mijn DZT heeft en de taak een tekst voor de klant (`werk/scherm.js:4209`). Bespreken met klant zet een afspraak als opmerking (PRJ-36).
- **Routes, functie of taak:** `GET /api/projectstappen/:id/opmerkingen` (`werk/projecten.mjs:979-985`); `POST /api/projectstappen/:id/opmerkingen` (`werk/projecten.mjs:996-1014`); `GET /api/projectstappen/:id/foto` (met `?f=`) (`werk/projecten.mjs:987-994`).
- **Regels:**
  - Tekst 1 tot 20000 tekens; alleen een foto mag ook, dan een vaste tekst (`werk/projecten.mjs:998-1000`). Het scherm begrenst het veld op 4000 (`werk/scherm.js:4308`).
  - Een foto blijft intern: niet samen met voor de klant (`werk/projecten.mjs:1002`).
  - Voor de klant alleen bij een punt met `bespreek_tekst` van een klant met een actief klantaccount (`werk/projecten.mjs:1003-1006`).
  - Het antwoord noemt wie met @naam gemeld is, volgens dezelfde regel als de inbox-trigger (`inbox_genoemd`), niet voor een klant (`werk/projecten.mjs:1010-1013`).
  - Een foto alleen via een opmerking van deze taak; het antwoord is het bestand met `cache: private, max-age=86400` (`werk/projecten.mjs:991-993`).
  - Audit `projectstap.opmerking` (`werk/projecten.mjs:1009`).
- **Gegevens:** schrijft `projectstap_opmerking`, `opmerking_foto` (via `bewaarFotos`, `werk/foto.mjs`), `audit_event`; leest `gebruiker`, `klant_toegang`.
- **Toets:** `werk/toets-partner.mjs`; `werk/toets.mjs:563`.
- **Zekerheid:** `[gecontroleerd]`; `werk/foto.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET/POST /api/projectstappen/:id/opmerkingen'`, `'GET …/foto'` | `werk/projecten.mjs:979`, `werk/projecten.mjs:996`, `werk/projecten.mjs:987` |
| `opmerkingenBlok` | `werk/scherm.js:4306` |
