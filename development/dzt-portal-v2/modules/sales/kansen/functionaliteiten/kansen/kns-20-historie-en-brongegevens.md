# KNS-20 Historie en brongegevens van een kans

**Module:** [Kansen](../../kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke wijziging aan een kans laat een regel in de historie na (aangemaakt, gewijzigd per veld, notitie, contact, actie, import). Het scherm toont de historie en de brongegevens: intern id, Notion-pagina, Attio-record, laatste import, laatste bewerking in Notion en in DZT, plus wat de import aan losse gegevens meebracht.
- **Stand in v1:** aan; zie KNS-13 voor de flag. `[gecontroleerd]`.
- **Wie:** wie de kans mag lezen (KNS-14).
- **Schermen:** DZT Sales › kans, uitklapdelen Historie en Brongegevens (`salesapp/salesapp.js:606-620`).
- **Routes, functie of taak:** `historie` (`salesdb/kansen.mjs:136-138`); de import schrijft haar eigen historie (`salesdb/import.mjs:108`). Gelezen in `GET /api/kansen/:id` (`salesdb/kansen.mjs:268`, `salesdb/kansen.mjs:271-272`).
- **Regels:** oud en nieuw als JSON, de auteur als tekst en het id van de gebruiker (`salesdb/kansen.mjs:136-138`). De import schrijft auteur "Import Notion" zonder gebruiker (`salesdb/import.mjs:108`). De app mag historie niet wijzigen of wissen (`migraties/1166-saleskansen.sql:95`). Het scherm toont `attio_brondata` en `paginatekst_bron` apart en de overige brongegevens als lijst (`salesapp/salesapp.js:618-620`).
- **Gegevens:** schrijft en leest `deal_historie`; leest `deal.brongegevens`.
- **Toets:** `salesdb/toets-kansen.mjs:90`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `historie` | `salesdb/kansen.mjs:136` |
| Historie en Brongegevens in het scherm | `salesapp/salesapp.js:606`, `salesapp/salesapp.js:610` |
