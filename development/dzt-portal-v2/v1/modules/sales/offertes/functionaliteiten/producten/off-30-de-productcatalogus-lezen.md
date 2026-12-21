# OFF-30 De productcatalogus lezen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van producten met code, naam, fabrikant, soort, rol, de huidige prijs, sinds wanneer en de bron; daarbij een venster per
  product met de hele prijshistorie. Zoeken op code, naam, fabrikant of rol. Inactieve producten staan grijs onderaan.
- **Stand in v1:** aan (`producten.mjs:273-293`, `app.js:2624-2674`). `[gecontroleerd]`.
- **Wie:** `product.lezen` (`producten.mjs:264`). Zonder `tarief.lezen` geen inkoop, leverancier, bron van een inkoop, opslag of prijsregel;
  in de historie alleen rijen met een verkoop- of MSRP-prijs (`producten.mjs:266-269`, `producten.mjs:281`, `producten.mjs:291-292`).
- **Schermen:** Instellingen › Producten in Command (`app.js:3129`, `toonProducten` in `app.js:2624`, `productVenster` in `app.js:2785`); de
  wizard (OFF-06) gebruikt dezelfde lijst (`sales/schermen.js:603`). Oude adressen `#producten` gaan naar `#instellingen/producten`
  (`app.js:386-387`).
- **Routes, functie of taak:** `GET /api/producten` (`producten.mjs:273`), `GET /api/producten/:id` (`producten.mjs:283`),
  `GET /api/producten/:id/foto` (`producten.mjs:460`).
- **Regels:** de huidige prijs is de laatste rij met ingangsdatum tot en met vandaag en minimumaantal 1 (`producten.mjs:18-20`). Per product
  ook het aantal prijsrijen, de rol, de geldende prijsregel, of er een foto is, de specs en de bron van de foto (`producten.mjs:275-280`). De
  lijst sorteert actief eerst, dan fabrikant en naam (`producten.mjs:280`). Het scherm markeert een prijs ouder dan een jaar en een verlopen
  prijs (`app.js:2630`, `app.js:2644-2645`). De foto gaat met `cache: private, max-age=300` (`producten.mjs:464`).
- **Gegevens:** leest `product`, `product_prijs`, `product_rol`, `prijsregel`, `product_media`, `gebruiker`.
- **Toets:** `toets.mjs:1607` en `toets.mjs:1682` (geldslot).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/producten'`, `'GET /api/producten/:id'`, `'GET /api/producten/:id/foto'` | `producten.mjs:273`, `producten.mjs:283`, `producten.mjs:460` |
| `HUIDIG`, `REGEL`, `zonderGeld` | `producten.mjs:19`, `producten.mjs:26`, `producten.mjs:269` |
| `toonProducten`, `productVenster` | `app.js:2624`, `app.js:2785` |
