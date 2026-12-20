# RIT-13 Een route vragen bij de routedienst

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één gedeelde functie vraagt bij Google Routes de afstand en de reistijd tussen twee punten met de auto. Deze module gebruikt haar voor de km (RIT-12); andere modules gebruiken haar voor reistijden.
- **Stand in v1:** aan; alleen met een sleutel in de geheimenstore (`vertrekadres.mjs:26-27`).
- **Wie:** geen scherm of recht; wie de functie aanroept.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `echteRoute({ van, naar, vertrek }, eigen)` (`vertrekadres.mjs:25-45`). Aanroepers buiten deze module: `dag/routes.mjs:18`, `mail/planblok.mjs:25`, het sleutelscript `sleutel-routes.mjs:6` (zie [koppelingen](../../koppelingen.md)).
- **Regels:**
  - De sleutel komt uit het geheim `routes-api` (op schijf `uren-routes-api`) of wordt meegegeven; zonder sleutel `{ fout: 'geen sleutel' }` (`vertrekadres.mjs:16`, `vertrekadres.mjs:26-27`, `geheimen.mjs:18`).
  - Een POST naar `routes.googleapis.com/directions/v2:computeRoutes`, vervoer auto, regio NL, alleen de velden afstand, duur, duur zonder verkeer en het eindpunt (`vertrekadres.mjs:29-34`).
  - Zonder vertrektijd zonder verkeer; met vertrektijd met verkeer (`vertrekadres.mjs:23`, `vertrekadres.mjs:34`).
  - `van` mag een adres of een punt met lengte- en breedtegraad zijn (`vertrekadres.mjs:33-34`).
  - Wacht hooguit 15 seconden (`vertrekadres.mjs:35`).
  - Geeft meters, minuten (naar boven afgerond), minuten zonder verkeer en het eindpunt; gooit nooit, een fout wordt `{ fout }` (`vertrekadres.mjs:22`, `vertrekadres.mjs:37-44`).
- **Gegevens:** geen tabel; extern `routes.googleapis.com`.
- **Toets:** in `toets.mjs` vervangen door een nep-route (`toets.mjs:1955-1987`); de echte functie: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `echteRoute`, `ROUTES_GEHEIM` | `vertrekadres.mjs:25`, `vertrekadres.mjs:16` |
