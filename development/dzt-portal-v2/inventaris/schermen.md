# Schermen en statische bestanden

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (2026-12-20 10:19).

**Hoe gemaakt:** `scripts/inventaris.py`, alleen tellen en zoeken. Pagina's: alle `.html`-bestanden buiten `docs/`. Paden: de vorm `'/pad': ['bestand', 'type']` in `server.mjs` (de tabel `STATISCH` en soortgenoten). Wie een pad mag openen (host en rol) staat hier niet; dat hoort bij de doorsnede over inloggen en rechten.

**Zekerheid:** wat hier staat, staat zo in de code `[gecontroleerd]`. Of de lijst volledig is, hangt af van het patroon: wat anders is geschreven, ontbreekt `[onbekend]`.

Pagina's: **26**. Paden in `server.mjs`: **79**. Service workers: 6. Manifesten: 8.

## Pagina's

| Module | Bestand | Paden die het serveren |
|---|---|---|
| (root) | `index.html` | `/` |
| (root) | `learning.html` | `/learning` |
| (root) | `login.html` | geen pad gevonden in `server.mjs` |
| care | `care/rapport.html` | `/carerapport` |
| content | `content/content.html` | `/content` |
| eigenaarslot | `eigenaarslot/slot.html` | geen pad gevonden in `server.mjs` |
| huisstijl | `huisstijl/voorbeeld-roadmap.html` | geen pad gevonden in `server.mjs` |
| inkooporder | `inkooporder/inkooporder.html` | `/inkooporder` |
| kantoorscherm | `kantoorscherm/board.html` | `/board` |
| kantoorscherm | `kantoorscherm/scherm.html` | `/dashboard` |
| kies | `kies/kies.html` | `/kies` |
| klantportaal | `klantportaal/login.html` | geen pad gevonden in `server.mjs` |
| klantportaal | `klantportaal/mijn.html` | `/mijn` |
| mailclient | `mailclient/mail.html` | `/mail` |
| marketing | `marketing/marketing.html` | `/marketing` |
| ontvangst | `ontvangst/onderweg.html` | `/onderweg` |
| oplevering | `oplevering/akkoord.html` | geen pad gevonden in `server.mjs` |
| oplevering | `oplevering/oplevering.html` | `/oplevering` |
| pakbon | `pakbon/pakbon.html` | `/pakbon` |
| portaal | `portaal/portaal.html` | `/portaal` |
| sales | `sales/sales.html` | `/sales` |
| salesapp | `salesapp/salesapp.html` | `/salesapp` |
| urenapp | `urenapp/urenapp.html` | `/urenapp` |
| vandaag | `vandaag/tekst.html` | `/tekst` |
| webofferte | `webofferte/link.html` | geen pad gevonden in `server.mjs` |
| werk | `werk/werk.html` | `/werk` |

## Service workers en manifesten

- `content/content.webmanifest`
- `learning/learning.webmanifest`
- `learning/sw.js`
- `mailclient/mail.webmanifest`
- `manifest.json`
- `portaal/portaal.webmanifest`
- `portaal/sw.js`
- `salesapp/salesapp.webmanifest`
- `schilwerker.js`
- `sw.js`
- `urenapp/sw.js`
- `urenapp/urenapp.webmanifest`
- `werk/sw.js`
- `werk/werk.webmanifest`

## Alle paden

| Pad | Bestand | Module | Type |
|---|---|---|---|
| `/` | `index.html` | (root) | text/html |
| `/app.js` | `app.js` | (root) | text/javascript |
| `/board` | `kantoorscherm/board.html` | kantoorscherm | text/html |
| `/board.js` | `kantoorscherm/board.js` | kantoorscherm | text/javascript |
| `/carerapport` | `care/rapport.html` | care | text/html |
| `/carerapport.js` | `care/rapport-scherm.js` | care | text/javascript |
| `/content` | `content/content.html` | content | text/html |
| `/content.js` | `content/scherm.js` | content | text/javascript |
| `/content.webmanifest` | `content/content.webmanifest` | content | application/manifest+json |
| `/dashboard` | `kantoorscherm/scherm.html` | kantoorscherm | text/html |
| `/dashboard.js` | `kantoorscherm/scherm.js` | kantoorscherm | text/javascript |
| `/dzt-app.css` | `dzt-app.css` | (root) | text/css |
| `/dzt-schil.js` | `dzt-schil.js` | (root) | text/javascript |
| `/financien-scherm.js` | `financien/scherm.js` | financien | text/javascript |
| `/icoon-180.png` | `iconen/icoon-180.png` | iconen | image/png |
| `/icoon-192.png` | `iconen/icoon-192.png` | iconen | image/png |
| `/icoon-512.png` | `iconen/icoon-512.png` | iconen | image/png |
| `/inbox.js` | `inbox/inbox.js` | inbox | text/javascript |
| `/inkooporder` | `inkooporder/inkooporder.html` | inkooporder | text/html |
| `/inkooporder.js` | `inkooporder/scherm.js` | inkooporder | text/javascript |
| `/jedag.js` | `jedag.js` | (root) | text/javascript |
| `/kies` | `kies/kies.html` | kies | text/html |
| `/kies.js` | `kies/scherm.js` | kies | text/javascript |
| `/learning` | `learning.html` | (root) | text/html |
| `/learning-sw.js` | `learning/sw.js` | learning | text/javascript |
| `/learning.js` | `learning.js` | (root) | text/javascript |
| `/learning.webmanifest` | `learning/learning.webmanifest` | learning | application/manifest+json |
| `/locatie-scherm.js` | `locatie/scherm.js` | locatie | text/javascript |
| `/logo-icon.png` | `offertekit/assets/logo-icon.png` | offertekit | image/png |
| `/logo-wit.png` | `iconen/logo-wit.png` | iconen | image/png |
| `/mail` | `mailclient/mail.html` | mailclient | text/html |
| `/mail.js` | `mailclient/scherm.js` | mailclient | text/javascript |
| `/mail.webmanifest` | `mailclient/mail.webmanifest` | mailclient | application/manifest+json |
| `/mailweergave.js` | `mailweergave.js` | (root) | text/javascript |
| `/manifest.json` | `manifest.json` | (root) | application/manifest+json |
| `/marketing` | `marketing/marketing.html` | marketing | text/html |
| `/marketing.js` | `marketing/scherm.js` | marketing | text/javascript |
| `/mijn` | `klantportaal/mijn.html` | klantportaal | text/html |
| `/mijn-login.js` | `klantportaal/login.js` | klantportaal | text/javascript |
| `/mijn.js` | `klantportaal/scherm.js` | klantportaal | text/javascript |
| `/offboarding-scherm.js` | `offboarding/scherm.js` | offboarding | text/javascript |
| `/offertestatus.js` | `offertestatus.js` | (root) | text/javascript |
| `/onderweg` | `ontvangst/onderweg.html` | ontvangst | text/html |
| `/onderweg.js` | `ontvangst/scherm.js` | ontvangst | text/javascript |
| `/oplevering` | `oplevering/oplevering.html` | oplevering | text/html |
| `/oplevering.js` | `oplevering/scherm.js` | oplevering | text/javascript |
| `/opslot.js` | `opslot.js` | (root) | text/javascript |
| `/orders.js` | `orders/scherm.js` | orders | text/javascript |
| `/pakbon` | `pakbon/pakbon.html` | pakbon | text/html |
| `/pakbon.js` | `pakbon/scherm.js` | pakbon | text/javascript |
| `/portaal` | `portaal/portaal.html` | portaal | text/html |
| `/portaal-sw.js` | `portaal/sw.js` | portaal | text/javascript |
| `/portaal.js` | `portaal/portaal.js` | portaal | text/javascript |
| `/portaal.webmanifest` | `portaal/portaal.webmanifest` | portaal | application/manifest+json |
| `/rekenaar.js` | `rekenaar.js` | (root) | text/javascript |
| `/ritten-schermen.js` | `ritten/schermen.js` | ritten | text/javascript |
| `/sales` | `sales/sales.html` | sales | text/html |
| `/sales-schermen.js` | `sales/schermen.js` | sales | text/javascript |
| `/sales.css` | `sales/sales.css` | sales | text/css |
| `/sales.js` | `sales/sales.js` | sales | text/javascript |
| `/salesapp` | `salesapp/salesapp.html` | salesapp | text/html |
| `/salesapp.js` | `salesapp/salesapp.js` | salesapp | text/javascript |
| `/salesapp.webmanifest` | `salesapp/salesapp.webmanifest` | salesapp | application/manifest+json |
| `/schilwerker.js` | `schilwerker.js` | (root) | text/javascript |
| `/sw.js` | `sw.js` | (root) | text/javascript |
| `/tekst` | `vandaag/tekst.html` | vandaag | text/html |
| `/tekst.js` | `vandaag/tekst.js` | vandaag | text/javascript |
| `/uren-offline.js` | `urenapp/offline.js` | urenapp | text/javascript |
| `/uren-sw.js` | `urenapp/sw.js` | urenapp | text/javascript |
| `/urenapp` | `urenapp/urenapp.html` | urenapp | text/html |
| `/urenapp-logica.js` | `urenapp/logica.js` | urenapp | text/javascript |
| `/urenapp.js` | `urenapp/urenapp.js` | urenapp | text/javascript |
| `/urenapp.webmanifest` | `urenapp/urenapp.webmanifest` | urenapp | application/manifest+json |
| `/werk` | `werk/werk.html` | werk | text/html |
| `/werk-offline.js` | `werk/offline.js` | werk | text/javascript |
| `/werk-sw.js` | `werk/sw.js` | werk | text/javascript |
| `/werk.js` | `werk/scherm.js` | werk | text/javascript |
| `/werk.webmanifest` | `werk/werk.webmanifest` | werk | application/manifest+json |
| `/zoek-scherm.js` | `zoek/scherm.js` | zoek | text/javascript |
