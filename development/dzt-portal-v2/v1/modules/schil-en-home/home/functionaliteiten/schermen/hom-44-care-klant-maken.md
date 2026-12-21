# HOM-44 Care-klant maken: het doorloopmenu

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Vijf stappen met elk één vraag (start, prijs, uren, contact, techneut), daarna een overzicht en één klik die het Care-contract maakt.
- **Stand in v1:** aan (`portaal/portaal.js:1507-1578`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft (`portaal/portaal.js:2802`).
- **Schermen:** `/#caremaken/<project>`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/carestart/:id`, `POST /api/care` (`portaal/portaal.js:1513`, `portaal/portaal.js:1554`).
- **Regels:** Heeft het project al een contract, dan staat er alleen een verwijzing (`portaal/portaal.js:1514`). De voorgestelde start is de eerste van de volgende maand, of van deze maand op de eerste dag (`portaal/portaal.js:1515`). Bedrag, periode en factuurklant komen vooraf uit de offerte van het project als die er is (`portaal/portaal.js:1517-1520`). Elke stap heeft een eigen controle voor het verdergaan (`portaal/portaal.js:1529-1544`). Het bedrag wordt gelezen met een komma als decimaalteken, of met punten als duizendtallen (`portaal/portaal.js:1524`). Opslaan kan niet twee keer tegelijk (`portaal/portaal.js:1551-1552`).
- **Gegevens:** Leest en schrijft via de module Care.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `careMaken`, `STAPPEN`, `centen`, `body` | `portaal/portaal.js:1511`, `portaal/portaal.js:1528`, `portaal/portaal.js:1524`, `portaal/portaal.js:1547` |
