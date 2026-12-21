# HOM-49 Concepten: voorstellen van het Kantoor met Ja of Nee

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De voorstellen van het Kantoor die op de eigenaar wachten, elk met Ja en Nee.
- **Stand in v1:** aan (`portaal/portaal.js:2127-2138`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft.
- **Schermen:** `/#concepten`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/kantoor`, `POST /api/kantoor` met `{ doe: id }` of `{ nee: id }` (`portaal/portaal.js:2067`, `portaal/portaal.js:2132-2137`).
- **Regels:** De zin op de kaart komt uit de soort van de actie en een van haar velden (`portaal/portaal.js:1953-1956`). Na Ja toont het scherm de zin van de server als die er is (`portaal/portaal.js:2132`). Lukt het lezen niet, dan staat er een foutregel (`portaal/portaal.js:2128`).
- **Gegevens:** Leest en schrijft via het Kantoor.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KANTOOR_SOORT`, `kantoorZin` | `portaal/portaal.js:1953`, `portaal/portaal.js:1956` |
| De lijst Kantoor | `portaal/portaal.js:2127` |
