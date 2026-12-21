# VSL-18 Gemaskeerde geheimen tonen aan de maker

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een ingesproken notitie ziet de maker onder "Gemaskeerd voor de AI" de originele waarden die in de tekst als `[geheim N]` staan.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** alleen de maker zelf en niet het agent-account (`notities.mjs:122-123`).
- **Schermen:** Command, de notitie in Notities: een inklapbaar blok met een genummerde lijst (`app.js:2118-2120`).
- **Routes, functie of taak:** het lezen van een notitie in de notitiemodule voegt `stemnotitie` toe als de notitie uit een stemnotitie komt (`notities.mjs:46-47`, `notities.mjs:121-123`); de route zelf hoort bij de module `notities`.
- **Regels:** de stand van de stemnotitie komt mee in elke notitie (`s.status AS stem`, `notities.mjs:46-47`). Status, schade, score en het voorstel komen voor iedereen die de notitie mag zien; `geheimen` alleen als de lezer de maker is en geen agent (`notities.mjs:122`). Het scherm toont het blok alleen als er geheimen zijn (`app.js:2118`).
- **Gegevens:** leest `stem_notitie`, `klant`.
- **Toets:** `stemnotitie/toets.mjs:121` (de maker ziet het origineel bij de notitie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Lezen bij de notitie | `notities.mjs:121-123` |
| Blok in `stemKaart` | `app.js:2118-2120` |
