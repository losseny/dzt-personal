# ZOE-21 Het belletje met teller in elke app

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in de kopbalk van elke app staat een belletje met het aantal ongelezen meldingen. Het ververst vanzelf zolang de app in beeld is.
- **Stand in v1:** aan. Het script wordt geserveerd als `/inbox.js` (`server.mjs:1193`).
- **Wie:** wie de pagina opent; geeft de route 404, dan verdwijnt het belletje (`inbox/inbox.js:79`).
- **Schermen:** elke pagina die `/inbox.js` laadt: Command (`index.html:1875`), het portaal (`portaal/portaal.html:681`), Service en Projecten (`werk/werk.html:424`), de Uren-app (`urenapp/urenapp.html:185`), Learning (`learning.html:134`), de Sales-schil (`salesapp/salesapp.html:172`), Sales (`sales/sales.html:24`) en Marketing voor wie niet extern is (`marketing/scherm.js:284`).
- **Routes, functie of taak:** `GET /api/inbox` via `haal` (`inbox/inbox.js:73-80`); `zetTeller` (`inbox/inbox.js:69-72`).
- **Regels:**
  - Zonder `header.kop` op de pagina doet het script niets, behalve de functie `dztInboxKop` beschikbaar maken (`inbox/inbox.js:10-12`).
  - De knop staat voor de menuknop als die in de kop staat, anders achteraan de kop (`inbox/inbox.js:31-32`). Heeft de pagina een `.appbar`, dan komt daar een kopie van de knop in (`inbox/inbox.js:34-36`).
  - De teller is verborgen bij nul en toont "99+" boven de 99; de naam voor een schermlezer is "Inbox" of "Inbox, N nieuw" (`inbox/inbox.js:72`).
  - Met het chat-icoon in beeld telt het belletje alleen wat geen chat of vermelding is; het aantal gesprekken gaat naar `window.dztGesprekTeller` met het signaal `dzt-gesprekteller` (`inbox/inbox.js:60`, `inbox/inbox.js:70-71`).
  - Verversen: elke 60 seconden en bij het terugkomen in beeld, alleen als de pagina zichtbaar is en de vorige keer meer dan 20 seconden geleden was (`inbox/inbox.js:427-430`).
  - De aanroep heeft een tijdslimiet van 15 seconden (`inbox/inbox.js:76`). Bij een andere fout dan 404 blijft de teller staan tot de volgende keer (`inbox/inbox.js:79`).
  - Bij 404 worden de knoppen verborgen en stopt de klok (`inbox/inbox.js:79`).
  - Het script gebruikt `h` en `dztApi` uit `dzt-schil.js`, dat op elke pagina eerder laadt (`inbox/inbox.js:20`).
  - De stijl van het belletje staat in `dzt-app.css` (`dzt-app.css:425-428`); die hoort bij de module schil.
- **Gegevens:** geen eigen opslag. De servicewerkers van de schillen nemen `/inbox.js` op in hun lijst van bestanden (`werk/sw.js:12`, `urenapp/sw.js:13`, `learning/sw.js:12`, `portaal/sw.js:29`).
- **Toets:** geen toets gevonden voor de knop en de teller; `sales/toets.mjs:27-29` en `werk/toets-offline.mjs:192` controleren alleen dat het bestand wordt geladen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De knop en de teller | `inbox/inbox.js:22-36` |
| `zetTeller` | `inbox/inbox.js:69` |
| `haal` | `inbox/inbox.js:73` |
| De klok | `inbox/inbox.js:427-430` |
| Het pad `/inbox.js` | `server.mjs:1193` |
