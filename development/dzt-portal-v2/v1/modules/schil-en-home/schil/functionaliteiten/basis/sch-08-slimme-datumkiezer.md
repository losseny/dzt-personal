# SCH-08 Slimme datumkiezer

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een datumveld waarin de gebruiker typt wat hij bedoelt (bijvoorbeeld morgen, een weekdag, volgende week, over 2 weken of een dag met maand), een snelknop kiest of het kalendertje opent.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:107-213`). `[gecontroleerd]`.
- **Wie:** geen recht; een onderdeel voor schermen.
- **Schermen:** geen eigen scherm; `portaal/portaal.js` gebruikt `dztDatum` (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** geen route. `window.dztLeesDatum(tekst, vandaag)` (`dzt-schil.js:107-153`), `window.dztToonDatum` (`dzt-schil.js:155-159`), `window.dztDatum` (`dzt-schil.js:164-213`).
- **Regels:** `dztLeesDatum` geeft een datum als `jjjj-mm-dd`, een lege tekst voor geen datum (`geen`, `leeg`, `-`, `x`, `weg` of niets, `dzt-schil.js:109`) of `null` als de tekst niet begrepen is (`dzt-schil.js:152`). Een weekdag is de eerstvolgende en nooit vandaag (`dzt-schil.js:135`). Een dag met maand zonder jaar is dit jaar, of volgend jaar als de datum al voorbij is (`dzt-schil.js:137-141`). Een datum die niet bestaat geeft `null` (`dzt-schil.js:142`). Eind van de week is de vrijdag; op zaterdag of zondag de vrijdag erna (`dzt-schil.js:122`). De kiezer toont bij een niet begrepen tekst een melding en zet de vorige waarde terug (`dzt-schil.js:188`). De snelknoppen zijn Vandaag, Morgen, Vrijdag, Volgende week, Over 2 weken, Eind maand, Kalender en Geen (`dzt-schil.js:192-196`). Met `laat` krijgt een datum in het verleden de klasse `laat` (`dzt-schil.js:181`).
- **Gegevens:** geen.
- **Toets:** `portaal/toets.mjs:533`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztLeesDatum` | `dzt-schil.js:107` |
| `window.dztToonDatum` | `dzt-schil.js:155` |
| `window.dztDatum` | `dzt-schil.js:164` |
