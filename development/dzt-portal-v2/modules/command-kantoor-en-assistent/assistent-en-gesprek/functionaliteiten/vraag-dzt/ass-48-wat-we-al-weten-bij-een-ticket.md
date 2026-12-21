# ASS-48 Wat we al weten bij een ticket

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op het ticketscherm toont een kaart wat er al bekend is: het apparaat van een storing met zijn laatste meldingen en het aantal in 30 dagen, eerder opgeloste tickets op hetzelfde apparaat of van dezelfde klant over hetzelfde; daarnaast de regels van Vraag DZT die passen. Een regel, geen AI.
- **Stand in v1:** achter de instelling `vraagdzt` (ASS-40); zonder toegang of zonder iets te melden verdwijnt de kaart (`werk/scherm.js:1284-1289`, `werk/scherm.js:1305`). `[gecontroleerd]`.
- **Wie:** wie Vraag DZT mag en het ticket mag zien via de ticketroute (een stagiair alleen zijn eigen ticket) (`vraagdzt/vraag.mjs:205-206`); de eerdere tickets alleen met `werk.gebruiken` (`vraagdzt/vraag.mjs:218`); regels in de schaduw alleen voor de eigenaar en de techlead (`vraagdzt/vraag.mjs:228`).
- **Schermen:** het ticketscherm van Werk (`werk/scherm.js:1046`, `werk/scherm.js:1286-1305`).
- **Routes, functie of taak:** `GET /api/werk/:id/weten` (`vraagdzt/vraag.mjs:204-230`).
- **Regels:**
  - Het apparaat: bij een ticket uit een storing het id uit `bron_ref`, of een apparaat met dit ticket; de laatste 5 meldingen en het aantal in 30 dagen (`vraagdzt/vraag.mjs:208-216`).
  - Eerder: klaar binnen 365 dagen, hetzelfde apparaat of dezelfde klant met woorden uit titel en omschrijving in titel of oplossing; hetzelfde apparaat eerst; hooguit 5 (`vraagdzt/vraag.mjs:219-225`).
  - De regels uit titel en het begin van de omschrijving (`vraagdzt/vraag.mjs:227-228`).
- **Gegevens:** leest `werkitem`, `apparaat`, `apparaat_melding`, `kennis_item`.
- **Toets:** `vraagdzt/toets.mjs:139` (het team op elk ticket, de stagiair alleen op het zijne).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werk/:id/weten'` | `vraagdzt/vraag.mjs:204` |
| `wetenKaart` | `werk/scherm.js:1286` |
