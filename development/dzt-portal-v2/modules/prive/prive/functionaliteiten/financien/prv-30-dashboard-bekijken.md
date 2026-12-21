# PRV-30 Financiën: het dashboard bekijken

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één scherm met het kwartaal tegen het doel, meldingen, inkomsten en uitgaven per maand of kwartaal, openstaande facturen,
  uitgaven per categorie met terugkerende kosten en een top tien, pipeline en leads, een prognose, de begroting, de investeringspoort en
  de instellingen. Elk getal is een knop die zijn bron toont; een raming staat er als RAMING bij. Geen model.
- **Stand in v1:** achter de flag `cc.financien`, die aan begint (true, `migraties/941-financien.sql:87`); uit = 404 (`financien/routes.mjs:93`).
- **Wie:** de eigenaar, nooit de agent (`financien/routes.mjs:93`, `server.mjs:392`).
- **Schermen:** Command `#financien` (`financien/scherm.js:90-226`, `financien/scherm.js:239`), geserveerd als `/financien-scherm.js`
  (`server.mjs:1198`); in het menu alleen met `ik.financien` (`app.js:253`, `app.js:561`, `dzt-schil.js:691`).
- **Routes, functie of taak:** `GET /api/financien?horizon=3|6|12` (`financien/routes.mjs:97-101`); `leesInvoer`
  (`financien/routes.mjs:36-83`); `maakStand` (`financien/kern.mjs:94-247`).
- **Regels:**
  - Horizon 3, 6 of 12 maanden, anders 3 (`financien/routes.mjs:99-100`).
  - Elk getal is gemaakt met `G()` of `N()` en heeft een bron; een raming heeft `raming: true` en een rekensom (`financien/kern.mjs:2-5`,
    `financien/kern.mjs:30-33`); de toets loopt dat na met `zonderBron` (`financien/kern.mjs:419-427`).
  - Een bron die niet te lezen is, wordt leeg met een zin waarom, nooit stil (`financien/routes.mjs:35`, `financien/routes.mjs:62-70`).
  - Harvest-facturen alleen lezen (`financien/routes.mjs:26-33`, `financien/routes.mjs:64`); Amex-posten met soort `prive` tellen niet
    (`financien/routes.mjs:51`).
  - Historie tot 24 maanden terug (`financien/kern.mjs:16`, `financien/kern.mjs:96-97`); de historie uit Excel telt alleen in maanden
    zonder banktransacties (`financien/kern.mjs:108`).
  - De cijfers komen niet in de lokale kopie op het toestel (`financien/scherm.js:5`).
  - Op het scherm geen rood: teal en grijs (`financien/scherm.js:3`).
- **Gegevens:** leest `finance.instelling`, `begroting`, `poort`, `terugkerend`, `historie`; `factuur`, `klant`, `bank_transactie`,
  `bank_import`, `geld_categorie`, `amex_transactie`, `offerte`, `offerte_versie`, `kantoor_lead` (`financien/routes.mjs:39-61`); extern
  Harvest en de Notion-pipeline via de server.
- **Toets:** `financien/toets.mjs:14-177`, `financien/toets.mjs:245`.
- **Zekerheid:** `[gecontroleerd]` op de opzet; de rekenregels in `financien/kern.mjs:140-247` en `272-363` zijn niet regel voor regel
  nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/financien'`, `leesInvoer`, `vanHarvest` | `financien/routes.mjs:97`, `36`, `27` |
| `maakStand`, `herkenTerugkerend`, `maakPrognose`, `gatNaarDoel` | `financien/kern.mjs:94`, `66`, `315`, `255` |
| `Financien.toon`, `getal` | `financien/scherm.js:90`, `financien/scherm.js:49` |
