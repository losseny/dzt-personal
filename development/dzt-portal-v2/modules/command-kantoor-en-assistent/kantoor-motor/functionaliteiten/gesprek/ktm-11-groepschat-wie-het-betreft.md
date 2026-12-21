# KTM-11 Groepschat: wie het betreft

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de weergave Groep stuurt de eigenaar één bericht aan "#kantoor"; de server kiest wie het betreft en die antwoordt.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** `groep` in het scherm Kantoor, keuzelijst "Wie het betreft" of een medewerker (`app.js:10564-10577`).
- **Routes, functie of taak:** `POST /api/kantoor {medewerker: 'auto', tekst}` (`kantoor/routes.mjs:625`); `kiesMedewerker` (`kantoor/kern.mjs:202-208`).
- **Regels:** precies één genoemde naam wint (`genoemdeMedewerker`, `kantoor/kern.mjs:197-201`); anders de meeste trefwoorden uit een vaste lijst (`TREFWOORDEN`, `kantoor/kern.mjs:186-195`); gelijk of niets gaat naar Chief (`kantoor/kern.mjs:207`). Geen model.
- **Gegevens:** zoals KTM-10.
- **Toets:** `kantoor/toets.mjs:1500`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kiesMedewerker`, `genoemdeMedewerker`, `NAMEN`, `TREFWOORDEN`, `groep` | `kantoor/kern.mjs:202`, `kantoor/kern.mjs:197`, `kantoor/kern.mjs:184`, `kantoor/kern.mjs:186`, `app.js:10564` |
