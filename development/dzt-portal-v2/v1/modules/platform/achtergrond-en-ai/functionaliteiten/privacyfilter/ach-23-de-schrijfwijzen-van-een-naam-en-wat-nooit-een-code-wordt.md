# ACH-23 De schrijfwijzen van een naam en wat nooit een code wordt

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van elke naam maakt het filter schrijfwijzen: de hele naam en afgeleiden zoals de voornaam, de achternaam of het eerste woord van een bedrijfsnaam. Een vaste lijst van woorden en de namen van het eigen bedrijf, het eigen team en de merken worden nooit een code.
- **Stand in v1:** aan, als onderdeel van ACH-22.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `varianten(soort, naam, nooit)` (`privacyfilter.mjs:86-111`), `naamPatroon(naam)` (`privacyfilter.mjs:74-78`), het opbouwen van de lijst in `maakFilter` (`privacyfilter.mjs:119-131`).
- **Regels:**
  - Een naam van meer dan 200 tekens of met een aanhalingsteken, een backslash of een apenstaartje valt weg (`privacyfilter.mjs:88`).
  - Bij een persoon telt alleen wat voor een streep of een haakje staat (`privacyfilter.mjs:87`).
  - Een naam korter dan drie letters en cijfers krijgt geen patroon (`privacyfilter.mjs:76`).
  - Het patroon negeert hoofdletters en accenten en laat tussen de woorden hooguit zes tekens witruimte of leestekens toe (`privacyfilter.mjs:46`, `privacyfilter.mjs:50`, `privacyfilter.mjs:77`).
  - Persoon: de hele naam; de voornaam bij drie letters of meer; de achternaam en de achternaam zonder tussenvoegsels bij vier letters of meer (`privacyfilter.mjs:96-101`).
  - Klant of bedrijf: de hele naam, de naam zonder rechtsvorm aan het eind en los het eerste woord. Is het eerste woord korter dan vier letters, een algemeen woord of een tussenvoegsel, dan telt de rest van de naam (`privacyfilter.mjs:34`, `privacyfilter.mjs:102-109`).
  - De hele naam van een persoon van één woord telt als afgeleide (`privacyfilter.mjs:95`).
  - Woorden in `ALGEMEEN` en `TUSSENVOEGSEL` worden nooit los een code (`privacyfilter.mjs:38-44`, `privacyfilter.mjs:92`).
  - Wat in `nooit` staat wordt nooit een code, ook niet met een rechtsvorm erachter (`privacyfilter.mjs:89`, `privacyfilter.mjs:120`).
  - Een afgeleide van een contactpersoon met een klant (`bij`) telt alleen als zijn hele naam of een schrijfwijze van die klant ook in de tekst staat (`privacyfilter.mjs:124-127`, `privacyfilter.mjs:149`).
  - Dezelfde letters uit twee namen: een hele naam gaat voor een afgeleide; twee afgeleiden delen hun voorwaarden (`privacyfilter.mjs:128-129`).
  - Elke schrijfwijze krijgt een eigen code: de voornaam en de hele naam van dezelfde persoon zijn twee codes (commentaar `privacyfilter.mjs:20-21`).
- **Gegevens:** geen.
- **Toets:** `privacyfilter.mjs:306-329`.
- **Zekerheid:** `[gecontroleerd]`. De inhoud van `ALGEMEEN` is niet overgenomen; de eigen namen in `EIGEN` en het eigen domein staan in `privacyfilter.mjs:27-28`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `varianten`, `naamPatroon` | `privacyfilter.mjs:86`, `privacyfilter.mjs:74` |
| `ALGEMEEN`, `TUSSENVOEGSEL`, `GRATIS`, `RECHTSVORM` | `privacyfilter.mjs:38`, `privacyfilter.mjs:44`, `privacyfilter.mjs:45`, `privacyfilter.mjs:34` |
| Het anker voor een afgeleide | `privacyfilter.mjs:125` |
