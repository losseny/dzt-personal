# ZOE-09 Het zoekvenster in Command

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in Command opent de gebruiker een venster met een zoekveld. Terwijl hij typt verschijnen de treffers per module, met filterknoppen en per groep een knop om alles van die module te tonen. Een klik op een treffer opent hem en sluit het venster.
- **Stand in v1:** aan in Command (`index.html:1887`). Draait Command binnen het portaal, dan verbergt de stijl de zoekknop in de zijbalk (`index.html:1839`) en haalt `app.js` het vergrootglas weg (`app.js:152`); het portaal heeft zijn eigen zoekvenster (module schil).
- **Wie:** iedereen die Command opent; de server beslist wat hij ziet (`zoek/scherm.js:3`).
- **Schermen:** Command (`index.html`): de knop `#zoekknop` bovenin de zijbalk (`index.html:1861`), het vergrootglas `#zoekknop2` in de kop (`index.html:1853`) en het venster `dialog#zoekvenster` (`index.html:1871`). Het script is `zoek/scherm.js`, geserveerd als `/zoek-scherm.js` (`server.mjs:1200`).
- **Routes, functie of taak:** `GET /api/zoek` met `q` en optioneel `module` (`zoek/scherm.js:38`); het object `Zoeken` met `open` (`zoek/scherm.js:8`, `zoek/scherm.js:71`).
- **Regels:**
  - Openen: een klik op een van de twee knoppen, Ctrl+K of ⌘K overal, of de toets `/` als de gebruiker niet in een veld typt en er geen ander venster open staat (`zoek/scherm.js:58-70`).
  - Op de telefoon krijgt de kop de focus en niet het veld; het toetsenbord komt pas als de gebruiker zelf in het veld tikt (`zoek/scherm.js:4`, `zoek/scherm.js:55`).
  - Na een toetsaanslag wacht het scherm 180 milliseconden voor het de route aanroept; het modulefilter gaat dan terug naar Alles (`zoek/scherm.js:47`).
  - Bij minder dan twee letters of cijfers toont het venster "Typ minstens twee letters." en roept het de route niet aan (`zoek/scherm.js:36`).
  - Een antwoord dat binnenkomt nadat er verder is getypt, wordt niet getoond (`zoek/scherm.js:35`, `zoek/scherm.js:39`).
  - Zonder verbinding: "Zoeken werkt alleen met verbinding." (`zoek/scherm.js:41`).
  - Niets gevonden: "Niets gevonden. Probeer een ander woord of het begin ervan." (`zoek/scherm.js:27`).
  - De filterknoppen tonen Alles met het totaal en elke module met haar aantal (`zoek/scherm.js:23-25`). Onder een groep met meer treffers dan getoond staat "Alle … tonen" (`zoek/scherm.js:31`).
  - Een link die met `https://` begint, opent in een nieuw tabblad (`zoek/scherm.js:18`).
  - Enter in het veld opent de eerste treffer; pijl omlaag zet de focus op de eerste treffer (`zoek/scherm.js:45`, `zoek/scherm.js:49`). Een tik naast het venster of de knop Sluit sluit het (`zoek/scherm.js:46`, `zoek/scherm.js:50`).
  - De zoekresultaten komen niet in de kopie op het toestel: het pad staat in `NIET_LOKAAL` (`zoek/scherm.js:6`, `app.js:5088`).
  - Het script gebruikt `$`, `h`, `vul`, `api` en `opTelefoon` uit `app.js` en laadt daarom na `app.js` (`zoek/scherm.js:1-2`).
- **Gegevens:** geen eigen opslag.
- **Toets:** geen toets gevonden voor `zoek/scherm.js`; `zoek/toets.mjs` dekt alleen de server.
- **Zekerheid:** `[gecontroleerd]`. Open: of in Command binnen het portaal twee luisteraars op Ctrl+K reageren (dit script en `dzt-schil.js:1280-1282`), zie [open vragen](../../open-vragen.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `Zoeken` | `zoek/scherm.js:8` |
| `haal` (aanroep van de route) | `zoek/scherm.js:34` |
| `teken` (chips en groepen) | `zoek/scherm.js:21` |
| `open` en de sneltoetsen | `zoek/scherm.js:52-70` |
| Het venster en de knoppen in de pagina | `index.html:1853`, `index.html:1861`, `index.html:1871` |
| Stijl van het zoekvenster | `index.html:1751-1768` |
