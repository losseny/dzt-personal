# MKT-18 Import uit Notion

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de contentagenda uit Notion (pilaren, posts in voorbereiding en het archief van gepubliceerde posts) in het portaal zetten. Eerst een droogloop die alleen telt, daarna de import die schrijft. Herhaalbaar.
- **Stand in v1:** aan als commando op de server; draait nooit in een ronde (`marketing/import.mjs:2-3`). `[gecontroleerd]`.
- **Wie:** wie het commando op de server draait; de database-rol is `eigenaar` (`scripts/marketing.mjs:13`).
- **Schermen:** geen scherm; uitvoer in de terminal (`scripts/marketing.mjs:17-24`).
- **Routes, functie of taak:** `npm run marketing -- import` en `npm run marketing -- import schrijf` (`package.json:64`, `scripts/marketing.mjs:1-3`, `scripts/marketing.mjs:9-10`); `importeer` (`marketing/import.mjs:111-181`), `notionNaarPost` (`marketing/import.mjs:66-90`), `blokkenNaarTekst` (`marketing/import.mjs:41-63`).
- **Regels:**
  - Leest met de sleutel `notion-lezen`; zonder sleutel stopt het commando (`scripts/marketing.mjs:11-12`). De maker van de posts wordt het account van de eigenaar, gezocht op een vast e-mailadres (`scripts/marketing.mjs:15`, adres niet overgenomen). De drie bronnen staan als vaste Notion-ids in `BRON` (`marketing/import.mjs:14`).
  - Zonder `schrijf` wordt niets geschreven, alleen geteld (`marketing/import.mjs:10`, `marketing/import.mjs:119`, `marketing/import.mjs:148`).
  - Pilaren: elke pagina met een naam, hooguit 80 tekens; bij een bestaande naam alleen `notion_id` aanvullen (`marketing/import.mjs:116-123`).
  - Overslaan: een pagina zonder titel; in de nieuwe lijst een pagina met bron AI-suggestie; in het archief alles wat niet Published is en elke titel die al in de nieuwe lijst staat (`marketing/import.mjs:69-72`, `marketing/import.mjs:135-136`).
  - Omzetten: status en visual via vaste tabellen, een onbekende status wordt `idee` (`marketing/import.mjs:16-19`, `marketing/import.mjs:73`, `marketing/import.mjs:82`); segmenten in kleine letters met `_`, alleen bekende (`marketing/import.mjs:81`); taal `en` alleen bij EN (`marketing/import.mjs:82`); cijfers en link alleen bij gepubliceerd, de link alleen naar linkedin.com en hooguit 430 tekens (`marketing/import.mjs:76`, `marketing/import.mjs:86`, `marketing/import.mjs:88`); een datum zonder tijd wordt 09:00 in Europe/Amsterdam (`marketing/import.mjs:153-154`); gepubliceerd zonder datum krijgt de laatste wijziging van de pagina (`marketing/import.mjs:85`). Velden worden ingekort tot de maxima en dat komt in de lijst Let op (`marketing/import.mjs:78`, `marketing/import.mjs:144`).
  - De auteur: de voornaam uit Notion moet op precies één actief account passen, anders blijft de auteur leeg (`marketing/import.mjs:124-126`).
  - De tekst: de pagina zelf; een pagina met versies of werkregels is een werkdocument, dan alleen het deel dat begint met Definitieve versie als tekst en de rest naar notities; zonder definitieve versie blijft de tekst leeg (`marketing/import.mjs:29-31`, `marketing/import.mjs:57-61`). Een LinkedIn-link uit een embed of bookmark telt als link van de post (`marketing/import.mjs:50`).
  - Herhaalbaar: `notion_id` is uniek (`migraties/1160-marketing.sql:51`). Een bestaande post met `row_version` 1 wordt bijgewerkt; een post die in het portaal is aangeraakt blijft ongemoeid (`marketing/import.mjs:158-162`).
  - Beeld alleen bij de eerste keer, hooguit 10, ophalen met een time-out van 30.000 ms, alleen JPEG of PNG tot 5 MB die bij Notion zelf staan (`marketing/import.mjs:49`, `marketing/import.mjs:167-175`, `marketing/import.mjs:105`).
  - Elke post in een eigen transactie (`marketing/import.mjs:155-178`). De import schrijft geen audit (geen aanroep van `audit` in `marketing/import.mjs`) en meldt niemand (`CLAUDE.md:2779`).
- **Gegevens:** schrijft `marketing_pilaar`, `marketing_post`, `marketing_beeld`; leest `gebruiker`; leest Notion.
- **Toets:** `marketing/toets-import.mjs` (puur vanaf regel 13, tegen het toetscluster vanaf regel 55).
- **Zekerheid:** `[gecontroleerd]`. `scripts/marketing.mjs` hoort volgens [indeling.md](../../../../../aanpak/indeling.md) bij `uitrol-en-bewaking`; hier beschreven omdat het alleen deze import start.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importeer`, `notionNaarPost`, `blokkenNaarTekst`, `alles`, `beeldType` | `marketing/import.mjs:111`, `marketing/import.mjs:66`, `marketing/import.mjs:41`, `marketing/import.mjs:92`, `marketing/import.mjs:105` |
| `BRON`, `STATUS`, `VISUAL`, `CIJFER` | `marketing/import.mjs:14`, `marketing/import.mjs:16`, `marketing/import.mjs:18`, `marketing/import.mjs:20` |
| Het commando | `scripts/marketing.mjs:9` |
