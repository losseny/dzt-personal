# CMD-08 Vensters, bevestigen en vragen

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gedeelde bouwstenen voor alle schermen: één venster voor formulieren (`venster`), een tweede venster erbovenop voor een
  bevestiging of een korte vraag (`bevestig`, `vraagTekst`), in plaats van `confirm()` en `prompt()` van de browser.
- **Stand in v1:** aan.
- **Wie:** iedereen.
- **Schermen:** `dialog#venster` (`index.html:1870`) en `dialog#vraagvenster` (wordt aangemaakt, `app.js:437-438`).
- **Routes, functie of taak:** `venster` (`app.js:419-428`), `sluit` (`app.js:429`), `vraagVenster` (`app.js:436-447`), `bevestig`
  (`app.js:451-455`), `vraagTekst` (`app.js:456-463`).
- **Regels:**
  - De focus gaat terug naar wat hem had bij openen (`app.js:421-423`).
  - Een veld met `autofocus` gaat voor; op de telefoon krijgt geen veld vanzelf de focus (`app.js:427`).
  - Een tweede vraag terwijl er een open is, telt voor de eerste als Annuleren (`app.js:439`).
  - Escape of Annuleren geeft `false` of `null` (`app.js:432-433`, `app.js:449`).
  - Bij gevaar is de laatste knop rood (`app.js:454`); een extra veld onder de vraag kan mee (`app.js:450-453`).
  - Een klik naast het venster sluit het (`app.js:610`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `venster`, `sluit` | `app.js:419-429` |
| `vraagVenster`, `bevestig`, `vraagTekst` | `app.js:436-463` |
