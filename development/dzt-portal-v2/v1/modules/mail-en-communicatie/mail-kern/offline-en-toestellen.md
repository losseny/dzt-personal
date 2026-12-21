# Mail-kern: offline en toestellen

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Op het toestel

- Command bewaart vooraf een kopie van `/api/v1/mailboxes`, `/api/v1/waiting`, `/api/v1/signatures`, de eerste pagina van de mappen `nieuw`, `gevraagd`, `urgent`, `todo`, `info` en `all`, hooguit 80 gesprekken en 20 concepten (`app.js:5341-5354`), plus de werklijst, de relaties, hooguit 20 relatiebeelden, 40 gesprekken en 20 concepten (`app.js:6359-6369`).
- Het losse venster `/mail` en de teller in het menu bewaren niets (`mailclient/scherm.js`, `dzt-schil.js:705-712`).
- Push: een inschrijving per toestel op de server in `push_toestel` (MLK-44).

## De wachtrij

- In de wachtrij mogen: Klaar of Heropen en een bak kiezen (`POST /api/v1/threads/:id/done|folder`, `app.js:5340`) en op een werkitem Akkoord, Niet nodig en Bewaar notitie (`app.js:5403`, `app.js:6344`). Bewaar alleen met `notitie.schrijven` (`app.js:6344`).
- Niet offline: een nieuw concept, uren boeken, een AI-concept, Goed, indelen en alles wat Gmail raakt (`app.js:5339`, `app.js:5401-5402`).
- Wat in de wachtrij staat, ziet de gebruiker meteen: een kaart verdwijnt uit een map waar hij niet meer hoort en een werkitem uit de lijsten (`app.js:5355-5375`, `app.js:6345-6357`).

## Bij een botsing

- Elke klik in de wachtrij gaat met de versie die de gebruiker zag en een eigen `Idempotency-Key`. Kwam er intussen nieuwe mail, dan weigert de server (409) en staat de klik bij "niet verwerkt"; de server gaat nooit stil over nieuwe mail heen (`app.js:5335-5338`, `mail/bakken.mjs:62-68`, `mail/werklijst.mjs:574`).
- Offline lezen markeert niets als gelezen (`app.js:5337`).
- Hoe "niet verwerkt" wordt getoond en opnieuw geprobeerd, staat in de gedeelde wachtrij van Command (`synchroniseer`, `app.js:6373`), die niet helemaal is gelezen.
