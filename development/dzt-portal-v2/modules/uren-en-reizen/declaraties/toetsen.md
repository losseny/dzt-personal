# Declaraties: toetsen

**Module:** [Declaraties](declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `declaraties/toets.mjs` | ja (`package.json:18`); los met `npm run toets:declaraties` (`package.json:25`); in `bouwpoort.json:18` | Puur: `verdeel`, `DEEL_MAX`, de teksten aan `vcsw` en `fleur`, `bundelInstelling` met ongeldige adressen en grens (`declaraties/toets.mjs:8-20`). Tegen het toetscluster met een nep-relay: de startwaarden van de migratie (`declaraties/toets.mjs:33-35`); de regel op de grens, zonder bestand, dagvergoeding, eigenaar en open week, audit zonder details (`declaraties/toets.mjs:65-71`); de dagmail, al gestuurd en stil (`declaraties/toets.mjs:76-86`); Bonnen: akkoord alleen voor de eigenaar, ongedaan (`declaraties/toets.mjs:93-105`); opnieuw beoordelen en de schaduwbundel (`declaraties/toets.mjs:110-117`); versturen, nooit twee keer, vast in de bundel (`declaraties/toets.mjs:123-138`); mislukt opnieuw, onbekend niet, alleen nieuwe bonnen in de volgende maand (`declaraties/toets.mjs:146-150`); geen adres (`declaraties/toets.mjs:156-158`); geen dubbel met de payroll (`declaraties/toets.mjs:169-173`); de migratie op een lege database (`declaraties/toets.mjs:179-181`) |
| `toets.mjs` (deel) | ja (`package.json:18`) | De bon: goedgekeurde week, type bij inhoud, bedrag, btw, Amex gekoppeld, bestand terug, niet andermans bon, ingediende week, export (`toets.mjs:2144-2183`); de module per persoon uit (`toets.mjs:2185-2198`); correctie (`toets.mjs:2210-2213`, `toets.mjs:2230`); opslag en doorbelasten (`toets.mjs:2221-2231`); de parkeerbon (`toets.mjs:2235-2269`) |
| `reiskosten-toets.mjs` (deel) | ja (`package.json:18`) | `openBonnen` levert niets bij een project met reisbudget (`reiskosten-toets.mjs:132-133`); de rest is module Ritten en reiskosten |

Wat de toetsen niet dekken, voor zover te zien in de gelezen regels:

- `DELETE /api/declaraties/:id` als losse handeling; `GET /api/bonopslag`.
- `POST /api/declaraties/:id` met `reis_id` en project: het bijwerken van `reis_plek` (DEC-08) is niet teruggevonden in de gelezen toetsregels `[onbekend]`.
- De schermen: het bonvenster in Command en de Uren-app, `akkoordKaart`, `kostenBlad` en de wachtrij.
- Het commando op de pc (`declaraties/bundel.mjs:240-257`); alleen `bundelInstelling` is getoetst.
- Een bundel van meer dan één deel aan `fleur` tegen het toetscluster; `verdeel` is alleen puur getoetst (`declaraties/toets.mjs:9`).
- De toegang per host (`server.mjs:239`, `server.mjs:250`, `server.mjs:1550`).
- De toetsen gebruiken verzonnen namen en adressen; die zijn hier niet overgenomen (`declaraties/toets.mjs:12-16`, `declaraties/toets.mjs:35`).
