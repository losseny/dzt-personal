# ZOE-36 Het paneel Mijn todo's op Home

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op Home in het portaal staat het paneel Mijn todo's met de tekst "alleen jij ziet dit": een formulier voor een nieuwe todo, de lijst met vinkje, tekst, datum, de knop Project en de knop ×.
- **Stand in v1:** aan. Het paneel staat in `portaal/portaal.js`, dat bij de module home hoort; het wordt hier beschreven omdat het het enige scherm van de eigen todo's is.
- **Wie:** wie Home opent; geeft de route een fout, dan toont het paneel "Laden lukte niet." (`portaal/portaal.js:975`, `portaal/portaal.js:1014`).
- **Schermen:** Home in het portaal, in de middelste kolom onder het paneel van vandaag (`portaal/portaal.js:785`).
- **Routes, functie of taak:** `mijnTodos(vandaag)` (`portaal/portaal.js:972-1016`); gebruikt de vijf routes van [ZOE-31](zoe-31-eigen-todos-lezen.md) tot en met [ZOE-35](zoe-35-een-todo-aan-een-project-hangen.md).
- **Regels:**
  - Na elke actie haalt het paneel de lijst opnieuw op (`portaal/portaal.js:976`).
  - Mislukt een actie, dan staat de tekst van de fout in het paneel; de getypte nieuwe todo blijft staan (`portaal/portaal.js:974`, `portaal/portaal.js:976`).
  - De kop toont het aantal open todo's (`portaal/portaal.js:1012-1013`).
  - Lege lijst: "Nog niets. Typ hierboven wat je niet wilt vergeten." (`portaal/portaal.js:1014`).
  - De knop Project staat er alleen als de route `project: true` gaf en de todo niet is afgevinkt (`portaal/portaal.js:1000`).
  - De datum kiest de gebruiker met de datumkiezer `dztDatum` van de schil (`portaal/portaal.js:997-999`, `portaal/portaal.js:1006`).
  - Home neemt `/api/eigentodo` op in de paden die het toestel bewaart voor lezen zonder verbinding (`portaal/portaal.js:12`); zie [offline en toestellen](../../offline-en-toestellen.md).
- **Gegevens:** geen eigen opslag buiten de kopie van Home.
- **Toets:** geen toets gevonden voor het paneel.
- **Zekerheid:** `[gecontroleerd]` voor de regels 970-1016 van `portaal/portaal.js`. De rest van Home is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `mijnTodos` | `portaal/portaal.js:972` |
| `regel` (één todo) | `portaal/portaal.js:990` |
| `teken` (formulier en lijst) | `portaal/portaal.js:1004` |
| Plaats op Home | `portaal/portaal.js:785` |
