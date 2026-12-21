# VSL-15 Een stemnotitie verwerken

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ronde maakt van elke wachtende stemnotitie een gewone notitie. Eén modelaanroep zonder gereedschap schoont de tekst op, stelt een klant en project voor en oordeelt of de notitie schadelijk is; de server beslist wat ermee gebeurt. Schadelijk of na drie onbruikbare antwoorden: privé en te beoordelen (`stemnotitie/routes.mjs:7-9`, `stemnotitie/kern.mjs:107-114`).
- **Stand in v1:** aan; geen flag. Alleen als de server een `stemModel` heeft (`server.mjs:1093`); in productie is dat `claude -p` met model haiku en een wachttijd van 60 s (`server.mjs:1768`). `[gecontroleerd]`.
- **Wie:** het systeem; de notitie komt op naam van de gebruiker van het toestel (`stemnotitie/routes.mjs:80`, `stemnotitie/routes.mjs:111-112`).
- **Schermen:** geen; de notitie staat in Notities met de kaart uit VSL-16 en VSL-17.
- **Routes, functie of taak:** direct na ontvangst via `stemNu` (`server.mjs:1092-1099`) en achtergrondtaak `stemnotitie` elke `60e3` ms, soort ai (`server.mjs:2314`, `achtergrond.mjs:46`); `stemRonde` (`stemnotitie/routes.mjs:79-131`); `kandidaten`, `stemPrompt`, `keurStem`, `besluit` (`stemnotitie/kern.mjs:59-128`).
- **Regels:**
  - Eén ronde tegelijk; komt er intussen een notitie bij, dan volgt nog een ronde (`server.mjs:1091-1097`).
  - Per ronde hooguit vijf notities met status `ontvangen` en de wachttijd voorbij, de oudste eerst (`stemnotitie/routes.mjs:80-81`).
  - Kandidaten: actieve klanten waarvan de naam, of een woord van vier of meer letters dat alleen in die klantnaam staat en niet algemeen is, in de tekst staat, met hun actieve projecten; plus klanten van een project waarvan de naam in de tekst staat. Geen enkele: alle actieve klanten zonder projecten (`stemnotitie/kern.mjs:50-70`, `stemnotitie/routes.mjs:70-73`).
  - De prompt zet de tekst tussen markeringen als data, met de lijsten en vijf regels; antwoord alleen JSON (`stemnotitie/kern.mjs:73-91`). Prompt-versie 1, model `haiku` (`stemnotitie/kern.mjs:14-15`).
  - Keuring: geldige JSON, `clean_text` niet leeg, `harm.flag` een boolean, categorie `oordeel`, `persoonlijk` of leeg, id's heel of leeg, `confidence` tussen 0 en 1; titel hooguit 120 tekens, tekst hooguit 20 000 (`stemnotitie/kern.mjs:94-105`).
  - Besluit: een klant- of project-id buiten de kandidaten wordt verworpen; een project telt alleen bij zijn klant; vanaf `DREMPEL` 0,7 gekoppeld, eronder alleen `voorstel_klant_id`; een opschoning korter dan 60 procent van de gemaskeerde tekst telt niet, dan de gemaskeerde tekst; zonder titel de eerste zin (hooguit 60 tekens) of "Ingesproken notitie" (`stemnotitie/kern.mjs:16`, `stemnotitie/kern.mjs:115-128`).
  - Schadelijk (`harm.flag`): status `gemarkeerd`, privé, geen klant of project, wel het voorstel (`stemnotitie/kern.mjs:124`).
  - Model onbereikbaar: telt niet als poging; fout als code en een minuut wachten; audit `stem.wacht` alleen als de code verandert (`stemnotitie/routes.mjs:88-94`).
  - Ongeldig antwoord: poging plus één, wachten `2 * poging` minuten, audit `stem.fout`; bij de derde poging (`MAX_POGINGEN`) een privé-notitie "Ingesproken notitie (niet verwerkt)" met de gemaskeerde tekst en status `review` (`stemnotitie/kern.mjs:17`, `stemnotitie/routes.mjs:95-107`).
  - Bij succes in één transactie: een notitie met de uuid van de stemnotitie; in `stem_notitie` de status, het notitie-id, voorstel, score, schade, model, prompt-versie, de geheimen, `ruw` leeg en `verwerkt_op`; audit `stem.<status>` met ids, `verworpen` en het aantal gemaskeerde geheimen (`stemnotitie/routes.mjs:108-119`).
  - Een databasefout bij één notitie telt als poging, wacht langer en breekt de ronde niet af (`stemnotitie/routes.mjs:120-128`).
  - Uitkomst `niets`, `ok` of `fout` met tellingen (`stemnotitie/routes.mjs:82`, `stemnotitie/routes.mjs:130`); fouten in het log alleen als code (`server.mjs:1096`).
- **Gegevens:** leest `stem_notitie`, `stem_toestel`, `klant`, `project`; schrijft `notitie`, `stem_notitie`, `audit_event`.
- **Toets:** `stemnotitie/toets.mjs:22-48` (kandidaten, keuren, besluit), `stemnotitie/toets.mjs:135` (gemarkeerd), `stemnotitie/toets.mjs:162` (model onbereikbaar), `stemnotitie/toets.mjs:174` (ongeldig antwoord), `stemnotitie/toets.mjs:182` (verworpen id), `stemnotitie/toets.mjs:206` (de regressieset).
- **Zekerheid:** `[gecontroleerd]`. De uitslag met het echte model staat alleen in `stemnotitie/fase0-bewijs.md:17` `[alleen documentatie]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `stemRonde`, `index` | `stemnotitie/routes.mjs:79`, `stemnotitie/routes.mjs:70` |
| `kandidaten`, `ALGEMEEN` | `stemnotitie/kern.mjs:59`, `stemnotitie/kern.mjs:51` |
| `stemPrompt`, `keurStem`, `besluit` | `stemnotitie/kern.mjs:73`, `stemnotitie/kern.mjs:94`, `stemnotitie/kern.mjs:115` |
| `stemNu`, `stemModel` | `server.mjs:1092`, `server.mjs:1768` |
