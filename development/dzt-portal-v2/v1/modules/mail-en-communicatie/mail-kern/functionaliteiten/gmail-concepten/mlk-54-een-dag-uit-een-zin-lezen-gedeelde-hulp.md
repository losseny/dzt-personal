# MLK-54 Een dag uit een zin lezen (gedeelde hulp)

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Verplaatst (21 december 2026):** het bestand `mail/cc-dagzin.js` hoort sinds het besluit van Losseny van 21 december 2026 bij de module mail-weging-en-concepten; de beschrijving staat nu in [MLW-46](../../../mail-weging-en-concepten/functionaliteiten/acties/mlw-46-de-dag-uit-een-zin-lezen.md). De tekst hieronder is de beschrijving van voor de verplaatsing.

- **Wat:** twee gekopieerde bestanden uit het Command Center: een lezer die uit een Nederlandse of Engelse zin een kalenderdag haalt ("morgen", "dinsdag", "23-10") ten opzichte van het moment van een bericht en datumhulp in Amsterdamse tijd.
- **Stand in v1:** aan als bibliotheek. `mail/cc-dagzin.js` wordt alleen gebruikt door `mail/acties.mjs` (`mail/acties.mjs:14`); `mail/cc-datum.js` door `mail/acties.mjs`, `mail/werklijst.mjs` en `mail/cc-dagzin.js` (`mail/acties.mjs:15`, `mail/werklijst.mjs:17`, `mail/cc-dagzin.js:3`). `[gecontroleerd]` (zoekopdracht).
- **Wie:** geen gebruiker.
- **Schermen:** geen.
- **Routes, functie of taak:** `dagUitZin`, `ankerVan`, `keurDag`, `schrijverKlok`, `overdagOpAmsterdamseKlok`, `DAGZIN_VERSIE`, `MAX_DAGEN_VOORUIT` (`mail/cc-dagzin.js:15`, `mail/cc-dagzin.js:47`, `mail/cc-dagzin.js:73`, `mail/cc-dagzin.js:105`, `mail/cc-dagzin.js:113`, `mail/cc-dagzin.js:903`, `mail/cc-dagzin.js:972`); `vandaagInAmsterdam`, `alsDatum`, `dagenTussen`, `volgendeDag`, `volgendeMaandag`, `datumSleutel`, `momentVan` (`mail/cc-datum.js:11-95`).
- **Regels:** niet hier wijzigen; fixes horen in het Command Center en worden opnieuw gekopieerd (`mail/cc-dagzin.js:1-2`, `mail/cc-datum.js:1-2`). Meer dan 60 dagen vooruit is geen dag (`mail/cc-dagzin.js:112-113`). Twijfel over het anker geeft geen dag (`mail/cc-dagzin.js:16-46`). In de werklijst geeft `volgendeMaandag` de deadline van een teamtodo (`mail/werklijst.mjs:588`).
- **Gegevens:** geen.
- **Toets:** geen eigen toets in de repo gevonden; de toets staat volgens het commentaar in het Command Center (`mail/cc-dagzin.js:7-8`) `[alleen documentatie]`.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen; de 1362 regels van `mail/cc-dagzin.js` zijn niet regel voor regel gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dagUitZin`, `ankerVan`, `keurDag` | `mail/cc-dagzin.js:972`, `mail/cc-dagzin.js:47`, `mail/cc-dagzin.js:903` |
| `volgendeMaandag`, `dagenTussen`, `vandaagInAmsterdam` | `mail/cc-datum.js:53`, `mail/cc-datum.js:28`, `mail/cc-datum.js:11` |
