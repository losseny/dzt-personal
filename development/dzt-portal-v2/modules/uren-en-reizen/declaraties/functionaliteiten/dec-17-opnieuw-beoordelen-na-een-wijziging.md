# DEC-17 Opnieuw beoordelen na een wijziging

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na een nieuwe, aangepaste, weggehaalde of gecorrigeerde bon gaan het besluit van die bon en de vanzelf-akkoorden van die dag terug naar geen besluit. De volgende ronde (DEC-16) beoordeelt ze opnieuw, omdat de som van de dag veranderd kan zijn.
- **Stand in v1:** aan; geen flag; geen scherm.
- **Wie:** loopt mee met DEC-02, DEC-03, DEC-04 en DEC-07.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `herbeoordeel` (`declaraties/bundel.mjs:52-53`), aangeroepen in `declaraties.mjs:90`, `declaraties.mjs:108`, `declaraties.mjs:124` en `declaraties.mjs:137`.
- **Regels:**
  - Zelfde persoon en dag; alleen `auto` of de bon zelf; alleen als er een besluit is (`declaraties/bundel.mjs:53`).
  - Bij aanpassen en corrigeren gaat ook een besluit van de eigenaar (`akkoord`, `afgewezen`, `wacht`) van die bon terug; bij inleveren en weghalen alleen de vanzelf-akkoorden van de dag (`declaraties.mjs:90`, `declaraties.mjs:124` zonder id).
  - Nooit een bon in een bundel buiten de schaduw (`declaraties/bundel.mjs:53`, `declaraties/bundel.mjs:43`).
  - `akkoord_door` en `akkoord_op` worden ook leeg (`declaraties/bundel.mjs:52`).
- **Gegevens:** schrijft `declaratie.akkoord`, `akkoord_door`, `akkoord_op`.
- **Toets:** `declaraties/toets.mjs:110-111` (opnieuw beoordeeld), `declaraties/toets.mjs:138` (een gebundelde bon nooit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herbeoordeel` | `declaraties/bundel.mjs:52` |
| `IN_BUNDEL` | `declaraties/bundel.mjs:43` |
