# PRF-04 De eigenaar haalt de foto van een collega weg

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar kan de profielfoto van een ander weghalen. Het commentaar noemt als reden misbruik (`profiel/routes.mjs:4`).
- **Stand in v1:** aan; geen flag (`profiel/routes.mjs:88`). `[gecontroleerd]`.
- **Wie:** alleen het account waarvan de e-mail gelijk is aan `EIGENAAR`; ieder ander krijgt bij andermans id 404, ook een manager (`profiel/routes.mjs:45`).
- **Schermen:** het portaal, `#profiel/<id>`: de knop Foto weghalen staat er alleen als `magFotoWeg` waar is en er een foto is, met een bevestiging (`portaal/portaal.js:1361-1364`).
- **Routes, functie of taak:** `DELETE /api/profielfoto/:id` (`profiel/routes.mjs:88`); `fotoWeg` (`profiel/routes.mjs:43-49`).
- **Regels:** Dezelfde functie als het weghalen van de eigen foto: de drie fotokolommen worden leeg (`profiel/routes.mjs:46`). Audit `profiel.foto` met code `weg` op de gebruiker van wie de foto was, alleen als er een foto was (`profiel/routes.mjs:47`). De andere velden van een profiel kan niemand anders wijzigen: er is geen route voor (`profiel/routes.mjs:65-66`).
- **Gegevens:** schrijft `profiel`, `audit_event`.
- **Toets:** `profiel/toets.mjs:73`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/profielfoto/:id'`, `fotoWeg` | `profiel/routes.mjs:88`, `profiel/routes.mjs:43` |
| de knop in `collega` | `portaal/portaal.js:1361` |
