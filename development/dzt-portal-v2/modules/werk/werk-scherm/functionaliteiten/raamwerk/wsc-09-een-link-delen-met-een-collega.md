# WSC-09 Een link delen met een collega

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop Delen bij een taak of ticket deelt de link: op de telefoon via het deelmenu van het toestel, anders naar het klembord. Er wordt niets verstuurd of opgeslagen.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen die de knop ziet; de link opent alleen wat de ontvanger zelf mag zien (commentaar `werk/scherm.js:46-47`).
- **Schermen:** waar de schermen van Service en Projecten `deelKnop` plaatsen.
- **Routes, functie of taak:** geen route; `deelKnop` (`werk/scherm.js:51`) roept `dztDeel` aan (`dzt-schil.js:613`).
- **Regels:**
  - De knop houdt de tik voor zich, zodat de kaart eronder niet opent (`werk/scherm.js:51`).
  - Volgens het commentaar deelt een ticket alleen zijn nummer en de link, omdat een titel een klantnaam kan bevatten; de link gaat via `?naar=` zodat hij na het inloggen het ticket opent (`werk/scherm.js:48-49`) `[alleen documentatie]`: dat staat in `dztDeel` en is niet gelezen.
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de knop; `dztDeel` hoort bij de module schil.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `deelKnop` | `werk/scherm.js:51` |
| `dztDeel` | `dzt-schil.js:613` |
