# FAC-24 Versturen vanuit de factuur

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een factuurconcept dat in Gmail klaarstaat vanaf het scherm van de factuur versturen, na een bevestiging en 10 seconden aftellen met Ongedaan. Het versturen zelf gebeurt door de route van de conceptenstapel in de module Mail; deze module levert alleen het scherm.
- **Stand in v1:** aan, alleen als de conceptenstapel versturen toestaat (`sales/schermen.js:2106-2107`). `[gecontroleerd]`.
- **Wie:** wie het scherm van de factuur ziet en een klaarstaand concept heeft; de sloten van het versturen staan in `mail/verstuur.mjs` (niet nagelezen).
- **Schermen:** knop Versturen… in de mailkaart als het concept klaarstaat (`sales/schermen.js:2055-2058`); knop Versturen… in het venster van FAC-22, dat eerst het concept klaarzet (`sales/schermen.js:2187-2189`); het venster Factuur versturen (`sales/schermen.js:2097-2140`).
- **Routes, functie of taak:** leest `GET /api/v1/concepten` en roept `POST /api/v1/concepten/:id/verstuur` aan (`sales/schermen.js:2104`, `sales/schermen.js:2116`), beide in de module Mail.
- **Regels:**
  - Geen toestemming of een andere stand dan `ok`: niets verstuurd, met een melding (`sales/schermen.js:2106-2107`).
  - Staat het concept niet meer in Gmail, heeft het geen ontvanger of een adres dat lijkt op een bekend adres (`tweeling`), dan niets verstuurd (`sales/schermen.js:2108-2112`).
  - Een nieuw adres (nooit eerder gemaild) wordt genoemd (`sales/schermen.js:2138`).
  - Na Ja telt het venster 10 seconden af; Ongedaan of het venster sluiten verstuurt niets (`sales/schermen.js:2124-2134`).
  - Een twijfelachtige uitkomst heet onbekend en wordt niet opnieuw geprobeerd (`sales/schermen.js:2117-2122`).
  - Na versturen ziet de mailcontrole (FAC-25) het concept in Verzonden.
- **Gegevens:** via de module Mail.
- **Toets:** geen toets gevonden die dit scherm dekt.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; `[onbekend]` voor de route van de module Mail.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `factuurVerstuur` | `sales/schermen.js:2097` |
| Toelichting in de code | `sales/schermen.js:2065-2070` |
