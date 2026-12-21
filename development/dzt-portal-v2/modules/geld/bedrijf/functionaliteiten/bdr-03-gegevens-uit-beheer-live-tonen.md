# BDR-03 Gegevens uit Beheer live tonen

**Module:** [Bedrijf](../bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naam, KvK-nummer, btw-id, adres, e-mail, telefoon, IBAN, BIC en betaaltermijn komen bij elke aanvraag vers uit de instelling `bedrijf` die in Beheer wordt gezet. De module schrijft ze nooit.
- **Stand in v1:** aan (`bedrijf/bedrijf.mjs:79-84`, `bedrijf/bedrijf.mjs:93`).
- **Wie:** lezen alleen de eigenaar (BDR-02). Wijzigen gebeurt in Beheer met `beheer.bedrijf` (`facturen.mjs:669`, module facturen).
- **Schermen:** het scherm Bedrijf in Sales; de tekst op het scherm zegt dat deze gegevens in Beheer worden gewijzigd (`sales/sales.js:97`).
- **Routes, functie of taak:** `uitBeheer` (`bedrijf/bedrijf.mjs:79`), aangeroepen in `GET /api/bedrijf` (`bedrijf/bedrijf.mjs:95`).
- **Regels:**
  - Velden en rubrieken: `naam`, `kvk`, `btw_id` onder registratie; `adres` onder adres; `email`, `telefoon` onder contact; `iban`, `bic`, `betaaltermijn_dagen` onder bank (`bedrijf/bedrijf.mjs:81-83`).
  - Een leeg veld geeft geen rij (`bedrijf/bedrijf.mjs:80`, `bedrijf/bedrijf.mjs:83`).
  - De betaaltermijn wordt getoond als het getal met `dagen` erachter (`bedrijf/bedrijf.mjs:83`).
  - De rubriek Bank komt alleen uit Beheer: de import schrijft nooit `bank` (`bedrijf/bedrijf.mjs:29-55`) en de tabel staat die rubriek niet toe (`migraties/1250-bedrijfsgegevens.sql:7`).
- **Gegevens:** leest `instelling`, sleutel `bedrijf`.
- **Toets:** `bedrijf/toets.mjs:38-40` (velden, volgorde, lege adres valt weg, bron Beheer); `bedrijf/toets.mjs:88` (IBAN in het antwoord komt uit Beheer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uitBeheer` | `bedrijf/bedrijf.mjs:79-84` |
| `BEHEER` | `bedrijf/bedrijf.mjs:9` |
| lezen van de instelling | `bedrijf/bedrijf.mjs:93` |
| schrijven in Beheer (andere module) | `facturen.mjs:667-686` |
