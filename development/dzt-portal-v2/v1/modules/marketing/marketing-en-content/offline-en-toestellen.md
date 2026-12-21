# Marketing en content: offline en toestellen

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Marketing** heeft geen offline-stand en geen eigen servicewerker; het scherm haalt alles van de server (`marketing/scherm.js:49`). De architectuurnotitie zegt dat Marketing nooit op een toestel staat (`docs/ARCHITECTURE.md:84`) `[alleen documentatie]`.

**De Content Hub** heeft geen offline-stand, maar wel drie dingen op het toestel:

- **Als app op het beginscherm** met een eigen manifest (`content/content.webmanifest`, start en scope `/content`), gelinkt vanuit `content/content.html:4`.
- **Delen naar DZT Content.** Het manifest is een share target (`content/content.webmanifest:15-20`). De servicewerker van Command (`/sw.js`, geregistreerd door `content/scherm.js:302`) zet de gedeelde video in de cache `dzt-gedeeld` onder `/content/gedeeld` en stuurt door naar `/content#gedeeld` (`sw.js:29-38`). De pagina haalt hem uit de cache, wist hem daar en uploadt hem (`content/scherm.js:128-135`). Lukt de upload niet, dan is de video uit de cache al weg (`content/scherm.js:133`) `[gecontroleerd]`.
- **Upload in delen** met een wake lock zodat het scherm aan blijft; de voortgang staat alleen in het geheugen van de pagina (`uploads`, `content/scherm.js:62`, `content/scherm.js:83`). Een upload die afbreekt, blijft op de server staan met status `upload` (`content/scherm.js:148`).

Een botsing: de Content Hub vraagt `row_version` en laadt bij 409 opnieuw (`content/scherm.js:284`); Marketing toont bij 409 de link Ververs (`marketing/scherm.js:194`). Er is geen wachtrij.
