# IDT-07 Uitloggen op dit toestel

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie met Google is ingelogd, logt uit op het toestel waar hij zit. De sessie verdwijnt uit de database en het cookie wordt gewist.
- **Stand in v1:** aan (`server.mjs:1408-1411`).
- **Wie:** wie een eigen sessie heeft. Via Access is er geen uitloggen in de app (`app.js:303`).
- **Schermen:** Command: de knop Uitloggen, alleen zichtbaar met `ik.sessie` (`app.js:321`).
- **Routes, functie of taak:** `POST /auth/uit` (`server.mjs:1408-1411`); `uit` (`google-login.mjs:106-110`); in het scherm `uitloggen` (`app.js:306-318`).
- **Regels:** De route vraagt JSON en weigert een vreemde herkomst (`server.mjs:1409`, `server.mjs:1173-1177`). Alleen de sessie van dit cookie wordt verwijderd (`google-login.mjs:108`). De route schrijft geen audit (`google-login.mjs:106-110`). Command vraagt eerst om bevestiging als er nog wijzigingen op het toestel wachten, wist dan de lokale kopie en een aantal sleutels in `localStorage` en gaat naar `/` (`app.js:306-317`).
- **Gegevens:** schrijft `sessie` (verwijderen).
- **Toets:** `toets.mjs:2856-2857` (de CSRF-regel en uitloggen).
- **Zekerheid:** `[gecontroleerd]`. Of de andere schillen (Uren-app, portaal, Werk) een eigen knop Uitloggen hebben, is niet gezocht buiten `app.js`, `dzt-schil.js`, `portaal/`, `urenapp/urenapp.js` en `werk/scherm.js`; daar is `/auth/uit` alleen in `app.js` gevonden.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /auth/uit` | `server.mjs:1408` |
| `uit` | `google-login.mjs:106` |
| `uitloggen` in Command | `app.js:306` |
| `csrf` | `server.mjs:1173` |
