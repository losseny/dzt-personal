# INK-19 Het vak Inkoop op de projectpagina

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de pagina van een project staan de inkoopfacturen van dat project met leverancier, open of betaald, Exact-stand, nummer,
  datum en bedrag, met het totaal waarin creditnota's afgetrokken zijn.
- **Stand in v1:** aan.
- **Wie:** de route vraagt `factuur.lezen` (`inkoop/inkoop.mjs:256`); het scherm toont het vak alleen met `cc.eigenaar`
  (`werk/scherm.js:267`, `werk/scherm.js:2247`).
- **Schermen:** de projectpagina in Werk, vak Inkoop (`inkoopBlok`, `werk/scherm.js:3666-3677`). Bij een fout verdwijnt het vak
  (`werk/scherm.js:3675`).
- **Routes, functie of taak:** `GET /api/inkoopproject/:id` (`inkoop/inkoop.mjs:255-262`).
- **Regels:**
  - Geen schaduwrijen; hooguit 200, nieuwste factuurdatum (of ontvangst) eerst (`inkoop/inkoop.mjs:257-259`).
  - Per rij de laatste Exact-stand (`inkoop/inkoop.mjs:258`).
  - Totaal in centen als BigInt, creditnota negatief, een leeg bedrag telt als nul (`inkoop/inkoop.mjs:260`).
  - Een onbekend project geeft een lege lijst, geen 404 `[gecontroleerd]` (`inkoop/inkoop.mjs:255-261`).
  - Zonder facturen de tekst dat het project in Geld › Inkoop gekozen wordt (`werk/scherm.js:3675`).
- **Gegevens:** leest `inkoopfactuur`, `inkoop_exact`.
- **Toets:** `inkoop/toets.mjs:460-468`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/inkoopproject/:id'` | `inkoop/inkoop.mjs:255` |
| `inkoopBlok` | `werk/scherm.js:3666` |
