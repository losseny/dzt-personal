# Identiteit: regels en harde grenzen

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Zonder identiteit niets.** Elke aanvraag die niet voor de identiteit wordt afgehandeld, krijgt zonder identiteit 401 of 503 (`server.mjs:1487-1497`) en zonder actief account 403 (`server.mjs:1499-1510`). Voor de identiteit lopen onder meer de gezondheidsroute, de lettertypen, het logo, de stijl, `/opslot.js` en de routes onder `/auth/` (`server.mjs:1305`, `server.mjs:1320-1326`, `server.mjs:1406`); de overige uitzonderingen horen bij andere modules (zie [koppelingen](koppelingen.md)).
- **Alleen de JWT telt.** De koppen die een proces op de machine zelf kan zetten worden niet gelezen (`access.mjs:6`).
- **Het subject is de sleutel.** Na de eerste koppeling vindt alleen hetzelfde `issuer` en `subject` het account; hetzelfde e-mailadres met een ander subject niet (`server.mjs:498-505`, `google-login.mjs:76-78`).
- **Een JWT van het ene adres telt niet op het andere** (`server.mjs:427-434`).
- **Lokaal is alleen lokaal.** Met een Cloudflare-kop is een aanvraag nooit lokaal (`server.mjs:367`, `server.mjs:426`).
- **Het agent-account** komt alleen binnen met de kop en het geheim op het lokale adres, nooit via Google, Access of lokaal zonder kop (`server.mjs:422-425`, `server.mjs:518`).
- **Ontbreekt een recht, dan is het nee** (`migraties/003-identiteit-en-rechten.sql:13`, `hulp.mjs:11`).
- **Nooit meer dan de rol.** Per persoon kan een module uit, nooit aan (`hulp.mjs:42`, `hulp.mjs:59`).
- **Geldrechten alleen bij de eigenaar** (`server.mjs:322`, `server.mjs:524`).
- **Niemand sluit zichzelf buiten.** Het eigen account houdt rol, actief en e-mailadres (`server.mjs:770`) en kan niet worden verwijderd (`server.mjs:812`).
- **Het account van de eigenaar en het agent-account** wijzigt alleen de eigenaar (`server.mjs:404-405`); ze kunnen niet worden verwijderd (`server.mjs:815-816`).
- **De rol admin of techlead** geeft alleen de eigenaar (`server.mjs:397-398`).
- **Een account met gegevens wordt niet verwijderd** (`server.mjs:817-825`).
- **Wat niet in de lijst staat, bestaat niet.** De sloten per adres en per rol geven 404 en geen 403 (`server.mjs:1333-1348`, `server.mjs:1542`, `server.mjs:1550`, `server.mjs:1557`, `server.mjs:1563`, `server.mjs:1569`, `server.mjs:1575`, `server.mjs:1589`).
- **Het tweede slot.** Inschrijven van een factor kan alleen als er nog geen is of na ontgrendelen (`eigenaarslot/slot.mjs:98-102`). De stand zet alleen het commando op de pc (`eigenaarslot/slot.mjs:250-257`, `migraties/1530-eigenaar-slot.sql:46-47`). `aan` kan alleen met een code-app en een passkey (`eigenaarslot/slot.mjs:254`). De laatste passkey kan niet weg zolang het slot aan staat (`eigenaarslot/slot.mjs:231`).
- **CSRF.** `POST /auth/uit` en elke `POST` op het tweede slot vragen JSON en weigeren een vreemde herkomst (`server.mjs:1409`, `server.mjs:1522`, `server.mjs:1173-1177`).
- **Mutatielaag.** De vijf routes onder `/api/gebruikers` lopen via de gewone router met een transactie; de laag zelf hoort bij de module server. De routes onder `/auth/` en `/api/eigenaarslot/` lopen daarbuiten en vragen geen `Idempotency-Key` (`server.mjs:1406-1421`, `server.mjs:1516-1529`); `google-login.mjs:73-89` en `eigenaarslot/slot.mjs:93-96` openen hun eigen transactie.
- **Cookies.** `HttpOnly` en `SameSite=Lax`; via https met het voorvoegsel `__Host-` en `Secure` (`google-login.mjs:32-34`, `eigenaarslot/slot.mjs:39-40`).
- **Vaste teksten.** De inlogpagina toont alleen teksten uit `LOGIN_MELDING`, nooit iets uit de adresbalk (`server.mjs:1250-1259`).
- **Niets in het log.** Een token, code, geheim of cookie komt niet in een melding (`access.mjs:8`, `google-login.mjs:8`, `eigenaarslot/slot.mjs:18`); gelogd worden een foutcode van de sleutelronde (`access.mjs:70-71`), een onverwachte fout bij de Google-login (`server.mjs:1419`) en de teller van de schaduw (`server.mjs:1534`).

## Audit

Acties die de gelezen code schrijft:

| Actie | Waar | Details |
|---|---|---|
| `gebruiker.access_gekoppeld` | `server.mjs:506` | `issuer` |
| `gebruiker.google_gekoppeld` | `google-login.mjs:79` | geen |
| `sessie.ingelogd` | `google-login.mjs:86` | `via: google` |
| `gebruiker.aangemaakt` | `server.mjs:757` | e-mail en rol |
| `gebruiker.gewijzigd` | `server.mjs:784-785` | de gewijzigde velden; bij een ander adres het oude en nieuwe adres |
| `gebruiker.toegang` | `server.mjs:795` | de lijst `uit` |
| `gebruiker.access_ontkoppeld` | `server.mjs:805` | geen |
| `gebruiker.verwijderd` | `server.mjs:827` | e-mail |
| `eigenaarslot.codeapp` | `eigenaarslot/slot.mjs:146` | geen |
| `eigenaarslot.passkey_toegevoegd` | `eigenaarslot/slot.mjs:175` | geen |
| `eigenaarslot.ontgrendeld` | `eigenaarslot/slot.mjs:208` | `via` |
| `eigenaarslot.fout` | `eigenaarslot/slot.mjs:208` | geen |
| `eigenaarslot.vergrendeld` | `eigenaarslot/slot.mjs:216` | geen |
| `eigenaarslot.herstelcodes` | `eigenaarslot/slot.mjs:223` | geen |
| `eigenaarslot.passkey_weg` | `eigenaarslot/slot.mjs:234` | geen |

Zonder audit in de gelezen code: uitloggen (`google-login.mjs:106-110`), een geweigerde login (`google-login.mjs:60-71`, `google-login.mjs:81`), een login via Access na de eerste koppeling (`server.mjs:497-512`), het opruimen van sessies (`achtergrond.mjs:272`), `POST codeapp/start` (`eigenaarslot/slot.mjs:125-135`), `zetStand` en `herstel` (`eigenaarslot/slot.mjs:251-263`) en een aanvraag die door een slot per adres of per rol 404 krijgt.
