# DEL-08 Maak ticket

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt van een bericht met een voorstel een intern ticket, met de titel, klant, omschrijving, prioriteit en toewijzing zoals hij ze in het formulier heeft gezet. Alleen deze klik maakt een ticket.
- **Stand in v1:** aan, maar alleen als de schakelaars `werk` en `werk.schrijver` allebei aan staan; anders 409 "tickets maken kan niet: de schrijfvlag voor Werk staat uit" (`deel/routes.mjs:113`, `werk/spiegel.mjs:19`, `werk/spiegel.mjs:22`). Hoe die schakelaars in productie staan, is `[onbekend]`.
- **Wie:** de eigenaar (`deel/routes.mjs:108`).
- **Schermen:** Werk, `#gedeeld`, knop Maak ticket (`werk/scherm.js:983-984`). Na succes een melding "<sleutel> gemaakt" met de knop Open naar het ticket, 8000 ms (`werk/scherm.js:934-936`).
- **Routes, functie of taak:** `POST /api/gedeeld/:id/ticket` (`deel/routes.mjs:107-124`); `maakTicket` (`werk/routes.mjs:94-109`).
- **Regels:**
  - Het bericht wordt met `FOR UPDATE` gelezen; bestaat het niet, dan 404 (`deel/routes.mjs:82-86`).
  - Staat het al op `ticket` (een tweede tik), dan komt hetzelfde ticket terug met `bestond: true`; nooit een tweede (`deel/routes.mjs:110-111`, `deel/toets.mjs:165-167`).
  - Alleen een bericht op `klaar` (met voorstel), anders 409 (`deel/routes.mjs:112`).
  - Titel 1 tot 500 tekens; omschrijving leeg of hooguit 100000 tekens; klant leeg of een bestaande klant; prioriteit leeg of 0 tot 4; toewijzing leeg of iemand uit `TEAM` (`deel/routes.mjs:114-118`). Het formulier stuurt de waarden van de velden, niet het voorstel zelf (`werk/scherm.js:984`).
  - `maakTicket` met bron `deel` en bron-ref `deel:<id>` (`deel/routes.mjs:119-120`). Met een bron-ref geeft `maakTicket` een bestaand ticket terug als dat er al is (`werk/routes.mjs:95-97`); de unieke index `werkitem_bron` laat er geen twee toe volgens het commentaar (`migraties/1152-deel.sql:22`). Het ticket krijgt een sleutel `SER-<n>`, soort `ticket`, status `todo` met een toewijzing en anders `triage` (`werk/routes.mjs:103`, `werk/routes.mjs:106-108`). De bron `deel` staat niet in de lijst van bronnen die bij een uitgevoerde overdracht zonder eigenaar in Triage komen (`werk/routes.mjs:101-102`).
  - Daarna status `ticket` met `werkitem_id` op het bericht (`deel/routes.mjs:121`).
  - Audit `deel.ticket` met het id van het bericht, `werkitem_id`, `sleutel`, `klant_id` en `toegewezen_aan`; geen tekst (`deel/routes.mjs:122`, `deel/toets.mjs:173-176`).
  - Het ticket blijft intern; het scherm zegt "de klant krijgt niets" (`werk/scherm.js:981`). In `maakTicket` is geen bericht naar buiten gevonden (`werk/routes.mjs:94-109`).
- **Gegevens:** leest `deelbericht`, `klant`, `feature_flag`, de teamlijst; schrijft `werkitem`, `deelbericht`, `audit_event`.
- **Toets:** `deel/toets.mjs:117` (zonder voorstel geen ticket), `deel/toets.mjs:153-171`.
- **Zekerheid:** `[gecontroleerd]`; de query `TEAM` (`werk/kern.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gedeeld/:id/ticket'` | `deel/routes.mjs:107` |
| `maakTicket` | `werk/routes.mjs:94` |
| `WERK_VLAG`, `SCHRIJVER_VLAG` | `werk/spiegel.mjs:19`, `werk/spiegel.mjs:22` |
| De knop in het scherm | `werk/scherm.js:983` |
