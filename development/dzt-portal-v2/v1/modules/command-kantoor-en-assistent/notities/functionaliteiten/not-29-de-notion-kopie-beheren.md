# NOT-29 De Notion-kopie beheren

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerder ziet of er een Notion-sleutel is, via welke integratie, hoeveel gedeelde notities in Notion staan, hoeveel een melding hebben en wanneer het laatst. Hij plakt de link van de Notion-pagina voor algemene notities.
- **Stand in v1:** aan als scherm en route; de ronde die de instelling gebruikt, wordt niet aangeroepen (zie [NOT-28](not-28-de-notion-kopie-van-notities.md)). `[gecontroleerd]`
- **Wie:** `koppeling.beheer` (`notion-notities.mjs:119`, `notion-notities.mjs:127`).
- **Schermen:** Command, Instellingen › Koppelingen, kaart "Notion-kopie" (`notionKopieKaart`, `app.js:2081-2093`, toegevoegd in `koppelingenTab`, `app.js:3177-3180`). Zonder sleutel toont de kaart een uitleg met de opdracht `npm run sleutel:notion-notities` (`app.js:2087`).
- **Routes, functie of taak:** `GET /api/notionnotities` (`notion-notities.mjs:118-125`), `PUT /api/notionnotities` (`notion-notities.mjs:126-134`).
- **Regels:** GET telt gedeelde, niet verwijderde notities, die met `notion_rv = row_version` en die met `notion_fout` (`notion-notities.mjs:121-123`). `via` is `command-center` of `eigen` (`notion-notities.mjs:124`). PUT haalt een id van 32 hexadecimale tekens uit de link, of `null` om te wissen; anders 400 (`notion-notities.mjs:128-130`). De waarde komt in `instelling` onder `notion_notities` als `{ pagina }`; audit `instelling.notion_notities` (`notion-notities.mjs:131-132`). De sleutel zelf zet het script `sleutel-notion-schrijven.mjs` (`package.json:80`; module Geheimen en koppelingen).
- **Gegevens:** leest `instelling`, `notitie`; schrijft `instelling`; `audit_event`.
- **Toets:** `toets.mjs:2545`, `toets.mjs:2561` (403 zonder recht).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakNotionNotitieRoutes`, `notionKopieKaart` | `notion-notities.mjs:115`, `app.js:2081` |
