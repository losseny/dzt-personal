# OFF-34 Prijsregels en productrollen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het prijsbeleid als tabel: prijsregels van soort opslag (op de inkoop), msrp (MSRP min een korting) of vast, met een historie van
  elke wijziging; en productrollen (wat een product is, zoals camera of server) met de prijsregel per rol. Een wijziging geldt meteen voor
  nieuwe offertes; een bestaande offerte houdt zijn bedragen.
- **Stand in v1:** aan (`producten.mjs:348-390`). `[gecontroleerd]`.
- **Wie:** rollen lezen met `product.lezen`, zonder prijsregel als `tarief.lezen` ontbreekt (`producten.mjs:349-354`); prijsregels lezen met
  `tarief.lezen` (`producten.mjs:369`); schrijven alleen met `tarief.schrijven` (`producten.mjs:356`, `producten.mjs:378`).
- **Schermen:** `prijsregelDeel` in `toonProducten`, alleen met `tarief.schrijven` (`app.js:2671`, `app.js:2680-2710`): tabel van regels, een
  formulier, per rol een keuzelijst en de historie (hooguit veertig in beeld).
- **Routes, functie of taak:** `GET /api/productrollen` (`producten.mjs:349`), `POST /api/productrollen` (`producten.mjs:355`),
  `GET /api/prijsregels` (`producten.mjs:368`), `POST /api/prijsregels` (`producten.mjs:377`).
- **Regels:** een rol heeft een code in kleine letters (2 tot 30), een naam, soort hardware of licentie en een bestaande prijsregel; de soort
  van een bestaande rol verandert niet (`producten.mjs:357-360`). Een prijsregel heeft een code (2 tot 40), naam en soort; opslag 100 tot 300,
  korting 0 tot 90; `standaard` blijft een opslag (`producten.mjs:379-382`). Beide zijn invoegen of bijwerken (`producten.mjs:361-362`,
  `producten.mjs:384-387`). De historie schrijft een trigger en is alleen toevoegen (`migraties/1586-productdatabase.sql:45-52`); de route
  geeft de laatste honderd (`producten.mjs:373-374`). Audit `productrol.aangemaakt` of `productrol.gewijzigd`, `prijsregel.aangemaakt` of
  `prijsregel.gewijzigd` (`producten.mjs:363`, `producten.mjs:388`). De beginregels en rollen staan in de migratie
  (`migraties/1586-productdatabase.sql:55-86`; waarden niet overgenomen).
- **Gegevens:** `prijsregel`, `prijsregel_historie`, `product_rol`; leest `product`, `gebruiker`.
- **Toets:** `toets.mjs:1682`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/productrollen'`, `'POST /api/productrollen'`, `'GET /api/prijsregels'`, `'POST /api/prijsregels'` | `producten.mjs:349`, `producten.mjs:355`, `producten.mjs:368`, `producten.mjs:377` |
| `prijsregelDeel` | `app.js:2680` |
| Trigger `prijsregel_bewaar` | `migraties/1586-productdatabase.sql:45` |
