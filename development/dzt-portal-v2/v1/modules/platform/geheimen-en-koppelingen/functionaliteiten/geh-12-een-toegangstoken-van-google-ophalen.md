# GEH-12 Een toegangstoken van Google ophalen en onthouden

**Module:** [Geheimen en koppelingen](../geheimen-en-koppelingen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** code op de server vraagt een kortlevend toegangstoken voor een bewaarde toestemming. Het token blijft in het geheugen tot kort voor het verloopt.
- **Stand in v1:** aan.
- **Wie:** geen recht in de functie; de aanroepers staan in [koppelingen](../koppelingen.md).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `toegang({ haal, geheim })` (`drive.mjs:63-75`).
- **Regels:** Een onthouden token geldt alleen bij dezelfde stempel van het geheim, dezelfde `haal` en voor de eindtijd (`drive.mjs:64-65`). Geen geheim: `null` (`drive.mjs:66-67`). Een geheim dat geen JSON is geeft een fout met het npm-commando om opnieuw aan te melden (`drive.mjs:62`, `drive.mjs:68`). Het token wordt gevraagd met `grant_type` `refresh_token` en een timeout van 20.000 ms (`drive.mjs:69-70`). Een weigering geeft een fout met de foutcode van Google of de status en hetzelfde commando (`drive.mjs:72`). Het token blijft in het geheugen tot `expires_in` (of 3600 seconden) min 300 seconden (`drive.mjs:73`). Voor een naam buiten de lijst `HINT` noemt de fout `sleutel:agenda` (`drive.mjs:62`).
- **Gegevens:** leest het geheim met de opgegeven naam; geen tabel.
- **Toets:** geen toets gevonden voor `toegang` zelf; `toets.mjs:1540` vervangt haar door een nepfunctie.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toegang`, `TOKENS`, `HINT` | `drive.mjs:63`, `drive.mjs:61`, `drive.mjs:62` |
