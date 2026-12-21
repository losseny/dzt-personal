# VSL-19 Opruimen na de bewaartermijn

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gemarkeerde of niet verwerkte stemnotitie die de maker na 30 dagen niet beoordeelde, wordt gewist zoals bij Wissen.
- **Stand in v1:** aan; geen flag. `[gecontroleerd]`.
- **Wie:** het systeem, op naam van de gebruiker van het toestel (`stemnotitie/routes.mjs:142`, `stemnotitie/routes.mjs:148-149`).
- **Schermen:** geen; de kaart in de notitie noemt de termijn (`app.js:2111`).
- **Routes, functie of taak:** achtergrondtaak `stemnotitie-opruimen`, elke `24 * 3600e3` ms, soort regel (`server.mjs:2315`, `achtergrond.mjs:46`); `stemOpruimen` (`stemnotitie/routes.mjs:141-154`).
- **Regels:** alleen status `gemarkeerd` of `review` met `verwerkt_op` ouder dan `BEWAAR_DAGEN` (30) (`stemnotitie/kern.mjs:18`, `stemnotitie/routes.mjs:142-143`). `bewaard`, `gepubliceerd` en `vrijgegeven` blijven staan. Per notitie een transactie met `wis` en audit `stem.gewist` met reden `termijn` (`stemnotitie/routes.mjs:144-151`). Een fout breekt de ronde af (`stemnotitie/routes.mjs:151`). Uitkomst `niets` of `ok` met het aantal (`stemnotitie/routes.mjs:153`).
- **Gegevens:** leest `stem_notitie`, `stem_toestel`; schrijft `notitie`, `stem_notitie`, `audit_event`.
- **Toets:** `stemnotitie/toets.mjs:189` (gemarkeerd na 30 dagen gewist; bewaard en gepubliceerd blijven).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stemOpruimen`, `wis`, `BEWAAR_DAGEN` | `stemnotitie/routes.mjs:141`, `stemnotitie/routes.mjs:134`, `stemnotitie/kern.mjs:18` |
| Taak | `server.mjs:2315` |
