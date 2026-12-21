# PUI-48 Herinnering in de inbox bij afloop

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** 90 dagen voor de einddatum van Care Plus en op de einddatum krijgt de eigenaar één regel in het belletje.
- **Stand in v1:** aan; geen vlag (`licentie/licentie.mjs:284-300`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, als die actief is en geen agent (`licentie/licentie.mjs:291`, `licentie/licentie.mjs:295`).
- **Schermen:** het belletje (soort `licentie`, door Licenties, app `licenties`, pad `#licenties`) (`licentie/licentie.mjs:293-294`), dat `/sales#licenties` opent (`inbox/inbox.js:124`).
- **Routes, functie of taak:** `licentieHerinnering` (`licentie/licentie.mjs:284-300`), in de taak `licentie` vóór de mail en vóór Gmail (`server.mjs:2377`).
- **Regels:**
  - Venster: actuele licenties met een einddatum van 30 dagen geleden tot 90 dagen vooruit (`licentie/licentie.mjs:277-278`).
  - De drempel: `90` als de einddatum binnen 90 dagen ligt, `0` op of na de einddatum tot 30 dagen erna (`regels/kern.mjs:140-146`).
  - Eén keer per SLC, einddatum en drempel via `licentie_herinnering`; die tabel blijft ook als de inboxregel verdwijnt (`licentie/licentie.mjs:290-296`, commentaar `licentie/licentie.mjs:281-282`).
  - Geen push en geen mail in deze stap (commentaar `licentie/licentie.mjs:282`).
  - DZT Regels zet met dezelfde drempels een regel op Open (regel `licentie_verloopt`, `regels/kern.mjs:111-122`; module Regels).
- **Gegevens:** schrijft `licentie_herinnering`, `inbox`; leest `licentie`, `klant`, `gebruiker`.
- **Toets:** `licentie/toets.mjs:72`, `licentie/toets.mjs:193`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `licentieHerinnering`, `leesBijnaVerlopen`, `herinneringTitel` | `licentie/licentie.mjs:284`, `licentie/licentie.mjs:277`, `licentie/licentie.mjs:275` |
| `drempelVan` | `regels/kern.mjs:142` |
