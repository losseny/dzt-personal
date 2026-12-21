# ASS-41 Een vraag stellen: sleutels, regels en de eigen index

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega typt een vraag in het zoekvenster en kiest Vraag DZT. De server zoekt zonder AI: sleutels in de vraag (ticket, projectcode, offertenummer, kabelnummer, productcode) geven een kaart; passende regels uit de kennisbank (Snelantwoord of Beslisboom) geven een antwoord als ze aan staan; daarna de zoekfunctie van het portaal en de kennisbank. Elke vraag wordt vastgelegd met de laag die antwoordde.
- **Stand in v1:** achter de instelling `vraagdzt` (ASS-40). `[gecontroleerd]`.
- **Wie:** zie ASS-40. Een ticketkaart alleen als de ticketroute het ticket aan deze gebruiker geeft (`vraagdzt/vraag.mjs:76-83`); project-, offerte-, kabel- en productkaarten alleen met `werk.gebruiken` (`vraagdzt/vraag.mjs:85`). Regels in de schaduw alleen voor de eigenaar en de techlead (`vraagdzt/vraag.mjs:61`, `vraagdzt/vraag.mjs:120-121`).
- **Schermen:** het zoekvenster (Ctrl+K) in de schil: bij een vraag (vraagteken of vier woorden of meer) staat Vraag DZT bovenaan, anders onderaan; bij niets gevonden vraagt Enter het meteen (`dzt-schil.js:1142`, `dzt-schil.js:1215-1216`, `dzt-schil.js:1250`). De kaarten, regels en kennisartikelen in `vraag` (`dzt-schil.js:1166-1197`).
- **Routes, functie of taak:** `POST /api/vraagdzt` (`vraagdzt/vraag.mjs:112-128`); `sleutels` (`vraagdzt/vraag.mjs:34-37`), `kiesRegels` (`vraagdzt/vraag.mjs:43-52`), `kaarten` (`vraagdzt/vraag.mjs:73-100`), `regelsVoor` (`vraagdzt/vraag.mjs:103-106`).
- **Regels:**
  - Alleen het veld `vraag`, 2 tot 1000 tekens (`vraagdzt/vraag.mjs:114-116`).
  - Een sleutel is een woord met een cijfer en een letter; hooguit 5 per vraag (`vraagdzt/vraag.mjs:33-37`). Per soort hooguit 5 treffers, offertes hooguit 3 (`vraagdzt/vraag.mjs:77`, `vraagdzt/vraag.mjs:87-92`).
  - Een offertekaart toont nummer, versie, titel, status en project, geen bedrag; een productkaart code, naam, fabrikant en soort, geen prijs (`vraagdzt/vraag.mjs:88-98`).
  - Een regel past bij minstens twee rakende woorden en minstens 40 procent van de zoekwoorden; hooguit 3 regels (`vraagdzt/vraag.mjs:39-52`).
  - De laag is `sleutel`, `snel`, `boom`, `index` of `geen` (`vraagdzt/vraag.mjs:123`).
  - De kennisbank doet mee als de vlaggen `learning` en `learning.kennis` aan staan (`vraagdzt/vraag.mjs:118`, `vraagdzt/vraag.mjs:122`, `zoek/zoek.mjs:171`, `zoek/zoek.mjs:179`).
  - Vastgelegd: de vraag, de laag, de treffers als soort en id, de regels in de schaduw en de duur in ms (`vraagdzt/vraag.mjs:125-126`). Het venster meldt dat de eigenaar de vragen kan lezen (`dzt-schil.js:1192`).
- **Gegevens:** schrijft `vraagdzt_vraag`; leest `werkitem`, `werk_alias`, `project`, `klant`, `offerte`, `projectdoc_kabel`, `product`, `kennis_item`.
- **Toets:** `vraagdzt/toets.mjs:12` (sleutels en keuze van regels), `vraagdzt/toets.mjs:114-121` (sleutels, geen IP of login, de stagiair).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/vraagdzt'`, `sleutels`, `kiesRegels`, `kaarten` | `vraagdzt/vraag.mjs:112`, `vraagdzt/vraag.mjs:34`, `vraagdzt/vraag.mjs:43`, `vraagdzt/vraag.mjs:73` |
| `vraag` in het zoekvenster | `dzt-schil.js:1166` |
