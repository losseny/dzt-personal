# PRF-28 De moeilijkheid van een ticket aanpassen

**Module:** [Profiel en team](../profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar of de techlead zet de moeilijkheid van een open ticket op laag, midden, hoog of expert. De moeilijkheid bepaalt hoeveel punten het ticket later oplevert.
- **Stand in v1:** aan; geen flag (`seizoen/routes.mjs:71-76`). `[gecontroleerd]`.
- **Wie:** de eigenaar of de rol `techlead`; anders 403 (`seizoen/routes.mjs:72`).
- **Schermen:** Werk, in het ticket: een keuzelijst als `magMoeilijkheid` waar is en het ticket open is, anders alleen de tekst; een schatting van het model staat erbij als (AI) (`moeilijkheidVeld`, `werk/scherm.js:4847-4856`).
- **Routes, functie of taak:** `POST /api/seizoen` met `{ moeilijkheid: { id, waarde } }` (`seizoen/routes.mjs:71-76`).
- **Regels:** Het id moet geldig zijn en de waarde een van de vier niveaus (`seizoen/routes.mjs:15`, `seizoen/routes.mjs:73`). De wijziging lukt alleen op een `werkitem` waarvan de soort niet `taak` is en de status niet in `DICHT` staat; anders 409 (`seizoen/routes.mjs:74-75`). `moeilijkheid_door` krijgt het id van wie het zette; een lege `moeilijkheid_door` betekent dat het model het bepaalde (`seizoen/routes.mjs:74`, `migraties/1086-seizoen.sql:9`). Een verzoek zonder `beloning` komt altijd in deze tak (`seizoen/routes.mjs:64`, `seizoen/routes.mjs:71`). De route schrijft geen audit.
- **Gegevens:** schrijft `werkitem` (kolommen `moeilijkheid`, `moeilijkheid_door`).
- **Toets:** `seizoen/toets.mjs:90`.
- **Zekerheid:** `[gecontroleerd]`; `DICHT` (`werk/kern.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de tak `moeilijkheid` | `seizoen/routes.mjs:71` |
| `moeilijkheidVeld` | `werk/scherm.js:4848` |
| `NIVEAUS` | `seizoen/routes.mjs:15` |
