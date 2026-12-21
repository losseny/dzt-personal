# VND-41 Naar huis

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de rijtijd met verkeer naar het vertrekadres, met de file in minuten en de aankomsttijd, aan het eind van de dag of na een afspraak.
- **Stand in v1:** aan (`dag/routes.mjs:1043-1081`).
- **Wie:** alleen de eigenaar.
- **Schermen:** het startscherm en de autostand (`app.js:7125-7136`).
- **Routes, functie of taak:** `POST /api/naarhuis { lat?, lng?, avond? }` (`dag/routes.mjs:1052`).
- **Regels:**
  - Begin: de positie als die meekomt (alleen in dit verzoek), anders het punt van de afspraak van net, anders het kantoor als de locatiestand `kantoor` zegt (`dag/routes.mjs:1061-1065`).
  - Zonder positie en met de stand `thuis`: `{ thuis: true }`; minder dan 400 m van huis ook (`dag/routes.mjs:1059`, `dag/routes.mjs:1072`).
  - `avond` zonder positie alleen als de stand kantoor of weg zegt (`dag/routes.mjs:1060`).
  - Eén meting per minuut per begin (`dag/routes.mjs:1066`); hetzelfde dagbudget (`dag/routes.mjs:1070`).
  - Antwoord alleen minuten, file en aankomst; nooit een adres of punt (`dag/routes.mjs:1048-1049`, `dag/routes.mjs:1073`).
  - Geen bon en geen audit (`server.mjs:1116`).
- **Gegevens:** de locatiestand via `huidigeStand` (module werknemers-en-locatie); leest `instelling`.
- **Toets:** `vandaag/toets.mjs:1481`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/naarhuis`, `naarHuis` | `dag/routes.mjs:1052`, `dag/routes.mjs:356` |
