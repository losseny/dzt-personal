# BEV-01 Meldingen van Microsoft ophalen (MSRC)

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem haalt de lijst met documenten van Microsoft op, leest de documenten die sinds de vorige keer veranderden en bewaart per maand één melding met de KB-nummers per Windows Server-versie, plus losse meldingen per CVE bij misbruik of bij een document buiten de gewone maand.
- **Stand in v1:** aan, achter de flag `beveiliging.bot` (beginwaarde true, `migraties/1435-securitybot.sql:72`). Ophalen loopt ook in de stand `schaduw`; alleen in de stand `uit` niet (`beveiliging/bot.mjs:223`).
- **Wie:** niemand; een achtergrondtaak.
- **Schermen:** geen scherm. De lijst in Service toont per bron wanneer er voor het laatst is opgehaald (BEV-07).
- **Routes, functie of taak:** geen route; de taak `beveiliging` (`server.mjs:2194-2198`) roept `beveiligingRonde` aan, die `ophaalRonde` aanroept (`beveiliging/bot.mjs:225`); het deel MSRC staat in `beveiliging/bot.mjs:55-66`; de lezers `msrcSinds` (`beveiliging/bronnen.mjs:100-104`) en `leesMsrc` (`beveiliging/bronnen.mjs:63-93`).
- **Regels:**
  - Hooguit eens per 6 uur, gemeten aan `beveiliging_cursor.op` van de bron `msrc` (`beveiliging/bot.mjs:33`, `beveiliging/bot.mjs:56`).
  - Adres: `MSRC_URL` met `/updates` voor de lijst en `/cvrf/<id>` per document (`beveiliging/bronnen.mjs:10`, `beveiliging/bot.mjs:57`, `beveiliging/bot.mjs:60`). Tijdslimiet 120 seconden voor de lijst en 300 seconden per document (`beveiliging/bronnen.mjs:15`, `beveiliging/bot.mjs:60`).
  - Welke documenten: `CurrentReleaseDate` na de cursor; zonder cursor na 40 dagen terug. Altijd alleen documenten met `InitialReleaseDate` in de laatste 60 dagen en een `ID` van 6 tot 12 tekens (`beveiliging/bronnen.mjs:100-103`). Oudste eerst (`beveiliging/bronnen.mjs:103`).
  - Per kwetsbaarheid tellen alleen oplossingen van `Type` 2 met een nummer van 6 tot 8 cijfers, op een product dat past op `RELEVANT`: Windows Server 2012 R2, 2016, 2019, 2022 of 2025, Windows 10 of 11, of .NET Framework op Windows (`beveiliging/bronnen.mjs:54`, `beveiliging/bronnen.mjs:70-78`).
  - De maandmelding bestaat alleen bij een document-id van de vorm `jjjj-Mmm` en bevat alleen Windows Server-versies (`beveiliging/bronnen.mjs:65`, `beveiliging/bronnen.mjs:80`, `beveiliging/bronnen.mjs:90-92`). Sleutel `msrc-maand:<id>`, titel "Windows- en .NET-updates <maand jaar>", zonder ernst en met `misbruikt` false (`beveiliging/bronnen.mjs:90`).
  - Een losse melding komt er als de kwetsbaarheid misbruikt wordt (een dreiging van `Type` 1 met "Exploited:Yes", of het CVE-nummer staat in de KEV-lijst van deze ronde) of als het document geen gewoon maanddocument is (`beveiliging/bronnen.mjs:81-82`). De ernst komt uit de dreiging van `Type` 3 (`beveiliging/bronnen.mjs:83`).
  - De KEV-lijst is alleen gevuld in een ronde waarin KEV ook is opgehaald; anders is hij leeg (`beveiliging/bot.mjs:47-54`, `beveiliging/bot.mjs:60`).
  - Bewaren met bron `msrc` en fabrikant `microsoft`; bij een bestaande sleutel worden titel, omschrijving, producten, ernst, score, link en `bijgewerkt` overschreven en blijft `misbruikt` waar als het al waar was (`beveiliging/bot.mjs:35-42`, `beveiliging/bot.mjs:61-62`).
  - De cursor krijgt de `CurrentReleaseDate` van het laatst verwerkte document, na de hele lus (`beveiliging/bot.mjs:63-65`).
- **Gegevens:** leest en schrijft `beveiliging_cursor`; schrijft `advisory`.
- **Toets:** `beveiliging/toets.mjs:28` (puur, de lezers) en `beveiliging/toets.mjs:119` (ophalen met een nep-fetch).
- **Zekerheid:** `[gecontroleerd]`; of de vormen van de bron nog kloppen met wat Microsoft nu levert is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ophaalRonde` (deel MSRC) | `beveiliging/bot.mjs:55` |
| `msrcSinds` | `beveiliging/bronnen.mjs:100` |
| `leesMsrc`, `RELEVANT`, `SERVER_VERSIE`, `windowsVan`, `maandNaam` | `beveiliging/bronnen.mjs:63`, `beveiliging/bronnen.mjs:54`, `beveiliging/bronnen.mjs:53`, `beveiliging/bronnen.mjs:56`, `beveiliging/bronnen.mjs:95` |
| `haalJson` | `beveiliging/bronnen.mjs:15` |
| `bewaar`, `cursor`, `zetCursor`, `tijdVoor` | `beveiliging/bot.mjs:35`, `beveiliging/bot.mjs:30`, `beveiliging/bot.mjs:31`, `beveiliging/bot.mjs:33` |
