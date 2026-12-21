# CMD-07 Hulp en uitleg

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de knop `?` naast de naam opent een venster met vijf korte regels over hoe Command werkt en een link naar de handleidingen in
  Learning.
- **Stand in v1:** aan. Op het portaal heet de titel "Zo werkt dit scherm" (`app.js:593`).
- **Wie:** iedereen.
- **Schermen:** de knop in `#wie` en `#wie2` (`app.js:322`); het venster `hulpVenster` (`app.js:591-602`).
- **Routes, functie of taak:** geen route; de link `HANDLEIDING` naar `learning.dztechnologies.dev/#kennis` (`app.js:590`).
- **Regels:** sluit eerst het menu als dat open is (`app.js:592`). De tekst staat vast in de code (`app.js:594-599`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `hulpVenster`, `HANDLEIDING` | `app.js:590-602` |
