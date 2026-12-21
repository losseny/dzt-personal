# CMD-25 De netbalk en opnieuw aanmelden

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een balk linksonder die zegt of de app offline is, of de aanmelding verlopen is (met Opnieuw aanmelden), hoeveel wijzigingen
  wachten en hoeveel niet verwerkt zijn.
- **Stand in v1:** aan.
- **Wie:** iedereen.
- **Schermen:** `#netbalk` (wordt aangemaakt, `app.js:6419-6420`; opmaak `index.html:132`).
- **Routes, functie of taak:** `zetNet`, `toonNet` (`app.js:6417-6433`).
- **Regels:**
  - Offline: "Offline" met het aantal dat wacht, of "je werkt met de kopie op dit apparaat" (`app.js:6423`).
  - Aanmelden verlopen: de knop gaat naar `/?aanmelden=1`; die navigatie gaat in `sw.js` zonder de klok van 3 s naar het netwerk
    (`app.js:6424-6426`, `sw.js:41-49`).
  - Met verbinding en iets in de wachtrij: "Versturen…" (`app.js:6427`).
  - Niet verwerkt als rode knop (`app.js:6428`).
  - Op het oude adres de melding van [CMD-15](../portaal/cmd-15-het-oude-adres-uren-naar-app.md) (`app.js:6429-6431`).
  - Zonder inhoud is de balk verborgen (`app.js:6432`).
- **Gegevens:** alleen in het geheugen (`net`, `app.js:5100`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `net` | `app.js:5100` |
| `zetNet`, `toonNet` | `app.js:6417-6433` |
