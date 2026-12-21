# CMD-42 De korte opening op Je dag

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een korte versie van de opening: alleen wat nu loopt, je taak (het eerste voorstel) en de volgende meeting. Sport, onderweg,
  reis, privé en training houden hun eigen inhoud.
- **Stand in v1:** aan in `jedag.js`; gebruikt door de momentkaart op Je dag (`#dagbeeld`, module vandaag-en-dag, `app.js:3618-3623`,
  `app.js:3651`).
- **Wie:** wie Je dag opent.
- **Schermen:** `#dagbeeld` (niet in deze module).
- **Routes, functie of taak:** `kortOpening` (`jedag.js:682-697`).
- **Regels:** kop alleen het eerste deel voor ` · ` (`jedag.js:695`); zonder taak "Geen taak die nu moet." (`jedag.js:692`); zonder
  volgende meeting "Geen meeting meer vandaag." (`jedag.js:693`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden voor `kortOpening` in de gelezen koppen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kortOpening` | `jedag.js:682-697` |
| Gebruik | `app.js:3623` |
