# CAR-13 Tickets van de reis in Service

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij onboarding, onderhoud en het verlopen van het certificaat maakt de ronde een ticket met een vaste titel en checklist voor de klant en het project van het contract.
- **Stand in v1:** alleen met `care.reis` aan (CAR-11) en met `werk.schrijver` aan; anders de code `werk_nog_linear` (`care/ronde.mjs:87`). `[gecontroleerd]`; de stand van `werk.schrijver` in productie is `[onbekend]`.
- **Wie:** de ronde; het ticket heeft geen toegewezene (`care/ronde.mjs:92`).
- **Schermen:** Service, Triage (de lijst zelf hoort bij de module service).
- **Routes, functie of taak:** `zetKlaar`, tak `ticket` (`care/ronde.mjs:86-98`); `ticketTekst` (`care/reis.mjs:88-96`); `maakTicket` (`werk/routes.mjs:94`).
- **Regels:** prioriteit 3 voor onderhoud, anders 2 (`care/ronde.mjs:92`). Bron `care`, `bronRef` `care:<contract>:<sleutel>`, zodat er nooit twee komen (`care/ronde.mjs:93`, `migraties/1134-care-reis.sql:35-37`). Een eigen transactie per ticket; audit `werkitem.nieuw` alleen als het ticket nieuw is (`care/ronde.mjs:89-97`). De checklists: toegang, Neryx-client, Fleet, nulmeting, contact en certificaat bij onboarding; updates, failover, schijven, certificaten, back-up en Neryx-meldingen bij onderhoud; aanvraag, verificatie, installatie en nieuwe datum bij het certificaat (`care/reis.mjs:89-94`).
- **Gegevens:** schrijft `werkitem` (via `maakTicket`), `audit_event`.
- **Toets:** `care/toets.mjs:113`, `care/toets.mjs:139`.
- **Zekerheid:** `[gecontroleerd]`; `maakTicket` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetKlaar` (ticket), `ticketTekst` | `care/ronde.mjs:86`, `care/reis.mjs:88` |
