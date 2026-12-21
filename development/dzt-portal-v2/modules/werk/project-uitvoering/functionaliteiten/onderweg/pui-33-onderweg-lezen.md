# PUI-33 Onderweg lezen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van wat besteld is en nog binnen moet komen (inkoopregels op besteld of bevestigd van lopende projecten), losse pakketten uit een verzendmail en wat de laatste 14 dagen binnenkwam.
- **Stand in v1:** achter de flag `werk` (false) (`ontvangst/ontvangst.mjs:115`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` met klant en project; `werk.eigen` zonder klant, project of losse pakketten; nooit het agent-account (`ontvangst/ontvangst.mjs:113-117`, `ontvangst/ontvangst.mjs:148-149`).
- **Schermen:** pagina `/onderweg` (`server.mjs:1225`, `ontvangst/onderweg.html`, `ontvangst/scherm.js:48-103`), ook op `support.` en `projecten.` (`server.mjs:251`); een tegel en een teller op het portaal (`portaal/portaal.js:268`, `portaal/portaal.js:328`, `portaal/portaal.js:779`).
- **Routes, functie of taak:** `GET /api/ontvangst` (`ontvangst/ontvangst.mjs:134-150`).
- **Regels:**
  - Onderweg: `projectstap` met `orderstatus` 3 of 4, niet klaar, van een niet-afgerond project; met de vervoerder en verwachte datum van een rij in `ontvangst` met stand `schaduw` of `onderweg` (`ontvangst/ontvangst.mjs:136-140`).
  - De leverancier komt uit de omschrijving van de regel, anders uit de mail (`ontvangst/ontvangst.mjs:141`, `ontvangst/ontvangst.mjs:30`). Digitaal (licentie) wordt herkend op tekst, omschrijving en projectnaam (`ontvangst/ontvangst.mjs:141`, `orders/inkoopstatus.mjs:49-53`).
  - Losse pakketten: stand `onderweg` zonder regel, hooguit 50, met de melding dat er meer zijn (`ontvangst/ontvangst.mjs:142-144`, `ontvangst/scherm.js:88-89`).
  - Binnen: stand `binnen` in de laatste 14 dagen, met wie afvinkte en of het van de lezer is (`ontvangst/ontvangst.mjs:24`, `ontvangst/ontvangst.mjs:145-147`).
  - `/onderweg#binnen/<id>` licht een pakket op en scrolt er één keer naartoe (`ontvangst/scherm.js:72-73`, `ontvangst/scherm.js:92`).
- **Gegevens:** leest `projectstap`, `project`, `klant`, `ontvangst`, `gebruiker`.
- **Toets:** `ontvangst/toets.mjs:69`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ontvangst'`, `poort`, `levVeld` | `ontvangst/ontvangst.mjs:134`, `ontvangst/ontvangst.mjs:114`, `ontvangst/ontvangst.mjs:30` |
| `teken`, `laad` | `ontvangst/scherm.js:48`, `ontvangst/scherm.js:96` |
