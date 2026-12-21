# CAR-22 Zelf een concept maken

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt zelf een concept voor een contract en een periode die voorbij is, bijvoorbeeld buiten de 30 dagen van de ronde.
- **Stand in v1:** aan, zonder flag (`care/rapport.mjs:558-569`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; voor ieder ander 404 (`care/rapport.mjs:560`).
- **Schermen:** `/carerapport`, kaart "Zelf een rapport maken" met een keuze uit de contracten en de vier laatste afgelopen periodes (`care/rapport-scherm.js:14-20`, `care/rapport-scherm.js:61-68`).
- **Routes, functie of taak:** `POST /api/carerapporten` (`care/rapport.mjs:559`); daarna `maakRapport` (CAR-18).
- **Regels:** het contract moet bestaan (`care/rapport.mjs:563`). De periode is de eerste dag van een maand of een kwartaal, volgens `rapport_maanden` van het contract (`care/rapport.mjs:564-565`). De periode moet voorbij zijn en het contract moet erin gelopen hebben (`care/rapport.mjs:566-567`). Een ticket voor de techneut alleen met `werk.schrijver` aan (`care/rapport.mjs:568`). Bestaat het rapport al, dan geeft de route dat (`care/rapport.mjs:389`). Hier geldt geen uitsluiting van een democlant in de route zelf (`care/rapport.mjs:562-568`).
- **Gegevens:** zie CAR-18.
- **Toets:** `care/toets-rapport.mjs:254`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carerapporten'`, `isPeriode`, `periodeEind` | `care/rapport.mjs:559`, `care/rapport.mjs:48`, `care/rapport.mjs:47` |
