# OFF-36 Productcatalogus uit Notion

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ronde die de productcatalogus in Notion leest en omzet naar `product`, `product_prijs` en `product_media`: per Notion-rij één
  product, prijzen alleen toevoegen als de Notion-prijs veranderde, specs nooit over een handwijziging heen, niets verwijderen.
- **Stand in v1:** uit: de functie `syncNotionProducten` wordt in de gelezen code alleen door de toets aangeroepen
  (`toets-offerte-uit-mail.mjs:7`, `toets-offerte-uit-mail.mjs:122-134`); volgens het commentaar las de catalogus tot 18 november 2026 elke
  zes uur uit Notion en is Command sindsdien de bron (`server.mjs:1946`). `[gecontroleerd]` (zoeken op de functienamen in `.mjs`, `.js` en
  `.json`).
- **Wie:** niet van toepassing.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `syncNotionProducten` (`producten-notion.mjs:70-114`), `leesCatalogus` (`producten-notion.mjs:58-67`),
  `notionNaarProduct` (`producten-notion.mjs:29-55`).
- **Regels:** de code komt uit het deel vóór ` · ` in de titel, het artikelnummer van de leverancier, een code tussen haakjes of uit de naam
  (`producten-notion.mjs:33-39`). Soort uit de categorie (`producten-notion.mjs:41`). Bij een vaste regel de verkoopprijs, anders de inkoop met
  de opslag uit een vaste tabel (`producten-notion.mjs:18-20`, `producten-notion.mjs:42-44`; waarden uit Strategie B.9, niet overgenomen). Twee
  rijen met dezelfde code: de eerste telt (`producten-notion.mjs:77`). Een nieuwe prijsrij nooit ouder dan de vorige Notion-prijs
  (`producten-notion.mjs:98-99`). Het id van de Notion-bron staat in de code (`producten-notion.mjs:15`).
- **Gegevens:** zou `product`, `product_prijs`, `product_media` schrijven; extern: Notion (alleen lezen).
- **Toets:** `toets-offerte-uit-mail.mjs:30-39`, `toets-offerte-uit-mail.mjs:122-134`.
- **Zekerheid:** `[gecontroleerd]` dat er geen aanroep is buiten de toets; of een script buiten de repo hem aanroept `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `syncNotionProducten`, `notionNaarProduct`, `CATALOGUS`, `OPSLAG` | `producten-notion.mjs:70`, `producten-notion.mjs:29`, `producten-notion.mjs:15`, `producten-notion.mjs:18` |
| Commentaar over het einde van de ronde | `server.mjs:1946` |
