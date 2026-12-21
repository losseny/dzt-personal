# SAM-15 Wat is er nieuw: het venster bij het openen van een app en Gezien

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het openen van een app verschijnt één keer een venster met de release notes sinds de laatste keer Gezien. Een note die een eigen melding oplost, draagt het label "Jouw melding". Sluiten met de knop Gezien, het kruisje, Escape of een klik naast het venster telt als gezien.
- **Stand in v1:** aan; geen vlag (`inbox/inbox.js:360-408`, `releases/releases.mjs:31-41`). `[gecontroleerd]`.
- **Wie:** de eigen kring, zonder het agent-account (`releases/releases.mjs:32-33`). Wie buiten de kring valt, krijgt een lege lijst en dus geen venster (`releases/releases.mjs:21`, `inbox/inbox.js:406`).
- **Schermen:** elke pagina die `inbox.js` laadt: het portaal (`portaal/portaal.html:681`), de Uren-app (`urenapp/urenapp.html:185`), Werk (`werk/werk.html:424`) en Command (`index.html:1875`). Het bestand `inbox/inbox.js` hoort bij de module zoeken-en-inbox.
- **Routes, functie of taak:** `GET /api/releases` (SAM-14) en `POST /api/releases` met `{ gezien: id }` (`releases/releases.mjs:31-41`).
- **Regels:** het venster opent alleen als er nieuwe notes zijn en er geen ander dialoogvenster open staat (`inbox/inbox.js:406`). Een 404 of geen verbinding geeft niets; een andere fout alleen de code in de console (`inbox/inbox.js:405`). Per note: versie, dag, titel, punten en het label bij `jouw` (`inbox/inbox.js:385-392`). Bij sluiten stuurt het scherm het hoogste id van de getoonde lijst (`inbox/inbox.js:398`, `inbox/inbox.js:371-374`); mislukt dat, dan gebeurt er niets (`inbox/inbox.js:373`). De route eist precies één veld `gezien` met een geldig id, anders 400 (`releases/releases.mjs:34-35`); een onbekende release geeft 404 (`releases/releases.mjs:36`). `release_gezien` heeft één rij per gebruiker en gaat nooit terug: bij een botsing blijft het hoogste id staan (`releases/releases.mjs:37-39`, `migraties/1199-releases.sql:19-23`). De route controleert niet of de gebruiker die release mag zien. De POST vraagt geen `Idempotency-Key`: het pad staat in `ZONDER_BON` (`server.mjs:1116`, `server.mjs:1137`). Geen audit in de route.
- **Gegevens:** schrijft `release_gezien`; leest `release`.
- **Toets:** `releases/toets.mjs:55-64` (gezien, nooit terug, onbekend, een extra veld).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/releases'` | `releases/releases.mjs:31` |
| `relVenster`, `toonNieuw`, `releases` | `inbox/inbox.js:366`, `inbox/inbox.js:376`, `inbox/inbox.js:403` |
| `ZONDER_BON` | `server.mjs:1116` |
