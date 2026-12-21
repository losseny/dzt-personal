# WNL-07 Signalen Stil en Te groot

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart krijgt een waarschuwing als een sessie lang niets meldt terwijl hij aan het werk is (Stil) of als hij vaak is samengevat (Te groot).
- **Stand in v1:** aan.
- **Wie:** de eigenaar, via het bord.
- **Schermen:** op de kaart van het scherm Werknemers: een oranje rand (klasse `stil`) en de labels "Stil: vastgelopen of pc slaapt" en "Te groot: N× samengevat, splits op" (`portaal/portaal.js:1800`, `portaal/portaal.js:1809-1810`).
- **Routes, functie of taak:** `signalen` (`werknemers/kern.mjs:99-102`), meegegeven in `GET /api/werknemers` (`werknemers/routes.mjs:98`).
- **Regels:**
  - Stil: stand `bezig` en `laatst` ten minste 30 minuten geleden (`STIL_NA_MIN`, `werknemers/kern.mjs:10`, `werknemers/kern.mjs:100`). Een andere stand is nooit stil (toets `werknemers/toets.mjs:41`).
  - Te groot: meer dan 3 compacties (`TE_GROOT_NA`, `werknemers/kern.mjs:11`, `werknemers/kern.mjs:101`).
  - Uitgerekend bij elke lezing van het bord, met de tijd van de server (`werknemers/routes.mjs:94`, `werknemers/routes.mjs:98`).
- **Gegevens:** de velden `stand`, `laatst` en `compacties` van `ai_sessie`.
- **Toets:** `werknemers/toets.mjs:38-41`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `signalen` | `werknemers/kern.mjs:99` |
| `STIL_NA_MIN`, `TE_GROOT_NA` | `werknemers/kern.mjs:10-11` |
