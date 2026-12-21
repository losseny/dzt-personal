# NOT-28 De Notion-kopie van notities

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kopie in één richting van elke gedeelde notitie naar Notion: één pagina per notitie onder de Notion-pagina van het project, anders van de klant, anders onder de pagina voor algemene notities. De pagina heeft een kop met een link naar het portaal en één tekstblok met de tekst, de vragen en de regels uit het dossier. Privé of verwijderd gaat naar de prullenbak.
- **Stand in v1:** niet aangeroepen. `syncNotionNotities` heeft geen aanroeper buiten `toets.mjs`; het commentaar in de server zegt "De notitiekopie naar Notion is weg (18 nov 2026 ...)" (`server.mjs:2351`). De imports `notionVraag` en `notionSleutel` staan nog in `server.mjs:52` zonder gebruik in de server. Het scherm toont nog de stand van de kopie (`app.js:2264`) en het beheer ervan (zie [NOT-29](not-29-de-notion-kopie-beheren.md)). `[gecontroleerd]`
- **Wie:** geen gebruiker.
- **Schermen:** in Command de regel bij de maker: "Privé: gaat niet naar Notion", "Notion: <fout>", "In Notion <tijd>" of "Notion volgt binnen enkele minuten" (`app.js:2264`).
- **Routes, functie of taak:** `syncNotionNotities` (`notion-notities.mjs:57-113`), `notionTekst` (`notion-notities.mjs:25-28`), `stukken` (`notion-notities.mjs:31-35`), `maakVraag` (`notion-notities.mjs:38-51`), `welkeSleutel` (`notion-notities.mjs:21`).
- **Regels:** zonder sleutel doet de ronde niets (`notion-notities.mjs:58-59`). De sleutel is het geheim `notion-schrijven`, anders `notion-cc` (`notion-notities.mjs:18-21`). Hooguit 50 notities per ronde, de oudste eerst (`notion-notities.mjs:57`, `notion-notities.mjs:68`). Een notitie met een andere ouder krijgt een nieuwe pagina; de oude gaat naar de prullenbak (`notion-notities.mjs:79-84`). Zonder ouder komt de reden in `notion_fout` (`notion-notities.mjs:85-88`). Bijwerken is twee verzoeken: titel en het blok (`notion-notities.mjs:101-103`). `notion_rv` wordt alleen gezet als `row_version` niet intussen veranderde (`notion-notities.mjs:98`, `notion-notities.mjs:103`). Tempo 350 ms na elk verzoek; bij 429 wachten op `retry-after` of 2 s, hooguit vier pogingen; wachttijd per verzoek 30 s; bij 401 stopt de ronde (`notion-notities.mjs:40-49`, `notion-notities.mjs:57`, `notion-notities.mjs:109`). Tekst in stukken van 2000 tekens (`notion-notities.mjs:31-35`). Notion-versie `2025-09-03` (`notion-notities.mjs:17`).
- **Gegevens:** leest `notitie`, `externe_ref`, `project`, `instelling`, `notitie_vraag`, `dossier_item`; schrijft `notitie` (`notion_page_id`, `notion_blok_id`, `notion_parent`, `notion_rv`, `notion_fout`, `notion_op`).
- **Toets:** `toets.mjs:2518-2560` (met een nep-Notion); `stemnotitie/toets.mjs:143`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `syncNotionNotities`, `maakVraag`, `notionTekst`, `welkeSleutel` | `notion-notities.mjs:57`, `notion-notities.mjs:38`, `notion-notities.mjs:25`, `notion-notities.mjs:21` |
