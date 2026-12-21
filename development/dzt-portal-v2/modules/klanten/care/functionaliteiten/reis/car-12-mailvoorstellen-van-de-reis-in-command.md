# CAR-12 Mailvoorstellen van de reis in Command

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een mailmoment (welkom, achter de schermen, einde proef) zet de ronde een concept klaar in de mailbox van de eigenaar in DZT Mail, aan het contactadres uit het contract, met een vaste tekst. Het concept wordt nooit verstuurd door de ronde.
- **Stand in v1:** alleen met `care.reis` aan (CAR-11); begint in de schaduw. `[gecontroleerd]`.
- **Wie:** de ronde, namens het account van de eigenaar (`care/ronde.mjs:70-71`); versturen is een handeling in de module mail.
- **Schermen:** het voorstel staat in Command als voorstel `care` (`care/ronde.mjs:83`, `migraties/1134-care-reis.sql:33-34`).
- **Routes, functie of taak:** `zetKlaar`, tak `mail` (`care/ronde.mjs:68-85`); teksten uit `mailTekst` (`care/reis.mjs:72-85`) en `onboardingMail` (CAR-17).
- **Regels:** zonder contactadres de code `geen_adres`; zonder mailbox van de eigenaar met de rol `editor` de code `geen_mailbox` (`care/ronde.mjs:69-72`). De sleutel van het concept is `carereis-contract-<id>-<sleutel>`; bij een herhaling geeft `maak` het eerste concept terug en wordt de tekst alleen bij revisie 1 gezet (`care/ronde.mjs:75-80`). De HTML-opmaak komt er alleen bij het eerste klaarzetten in (`care/ronde.mjs:82`). De tekst voor het einde van de proef is Nederlands of Engels met de datum en de contactnaam als aanhef (`care/reis.mjs:76-83`).
- **Gegevens:** schrijft `mail_drafts` (via `maakConcepten`); leest `app_users`, `mailbox_grants`, `mailboxes`.
- **Toets:** `care/toets.mjs:106-113`, `care/toets.mjs:177` (aanpassen maakt de opmaak leeg).
- **Zekerheid:** `[gecontroleerd]`; `maakConcepten` en `metTransactie` uit de module mail zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetKlaar` (mail), `mailTekst` | `care/ronde.mjs:67`, `care/reis.mjs:72` |
