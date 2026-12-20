# HOM-41 Feedback van het team beoordelen

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De eigenaar ziet alle meldingen van het team met het oordeel en advies erbij, typt zijn besluit, zet een melding op uitvoeren, klaar of niet doen, stelt de melder een vraag in de chat en ziet de check-in van de week.
- **Stand in v1:** aan (`portaal/portaal.js:1580-1757`). `[gecontroleerd]`.
- **Wie:** Wie `ik.command` heeft; een ander ziet op `#feedback` Home (`portaal/portaal.js:2780`, `portaal/portaal.js:2789`).
- **Schermen:** `/#feedback`.
- **Routes, functie of taak:** Geen eigen route. `GET /api/feedback?alle=1`, `POST /api/feedbackstand`, `GET /api/feedbackbeeld?id=`, `POST /api/chat`, `POST /api/chat/:id` (`portaal/portaal.js:1582`, `portaal/portaal.js:1600`, `portaal/portaal.js:1626`, `portaal/portaal.js:1649`, `portaal/portaal.js:1662-1663`).
- **Regels:** Indeling: te beslissen, wacht op uitvoering, afgerond in de laatste zeven dagen en eerder afgehandeld (`portaal/portaal.js:1737-1754`). Uitvoeren vraagt een besluit van hooguit 2000 tekens en zet de stand op `opgepakt` met het besluit (`portaal/portaal.js:1641`, `portaal/portaal.js:1646-1650`). De knop Klaar staat er niet meer zodra een melding op uitvoering wacht (`portaal/portaal.js:1633`). Een getypt besluit blijft in het veld tot het is opgeslagen (`portaal/portaal.js:1639-1642`). Vraag door stuurt de vraag als chatbericht aan de melder en zet een nieuwe melding op `gezien` (`portaal/portaal.js:1655-1669`). De kaart van de check-in toont wie invulde, het gemiddelde, de trend en de antwoorden per persoon (`portaal/portaal.js:1674-1695`).
- **Gegevens:** Leest en schrijft via de modules Feedback en Chat. De antwoorden van de check-in zijn gegevens van medewerkers en zijn hier niet overgenomen.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]`. De routes zelf zijn niet gelezen; zij horen bij een andere module (zie [koppelingen](../../koppelingen.md)).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `feedbackScherm` | `portaal/portaal.js:1580` |
| `kaart`, `besluitVak`, `voerUit`, `vraagDoor`, `ciKaart` | `portaal/portaal.js:1614`, `portaal/portaal.js:1640`, `portaal/portaal.js:1646`, `portaal/portaal.js:1655`, `portaal/portaal.js:1674` |
| `FB_TAG`, `FB_OORDEEL` | `portaal/portaal.js:1505-1506` |
