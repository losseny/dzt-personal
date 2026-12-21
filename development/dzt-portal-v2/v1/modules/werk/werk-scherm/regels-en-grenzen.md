# Werk-scherm: regels en grenzen

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de schil altijd afdwingt of nooit doet, los van één functionaliteit.

- **De server beslist wat iemand ziet.** Het scherm verbergt knoppen en schermen op de rechten uit `/api/ik`, maar elke route keurt zelf (commentaar `werk/scherm.js:3-4`, `server.mjs:245-246`). Op `service.` en `projecten.` bestaat niets buiten `WERK_PAD`, `WERK_SCHIL` en `/` (`server.mjs:1339`).
- **De partner ziet alleen Projecten,** in de router (`werk/scherm.js:4993`), in het menu (`werk/scherm.js:5035`) en op de server (`server.mjs:1554-1558`).
- **Nooit `innerHTML` met tekst van gebruikers;** Markdown wordt met DOM-elementen opgebouwd en een link gaat alleen naar `http(s)` of een eigen bijlage (`werk/scherm.js:223-225`). De iconen zijn vaste tekst in de code (`werk/scherm.js:40`).
- **Elke wijziging heeft een `idempotency-key`,** ook in de wachtrij; dezelfde handeling na een time-out stuurt dezelfde sleutel (`werk/scherm.js:73`, `werk/scherm.js:80`, `werk/offline.js:315`).
- **Nooit een login, wachtwoord, IP-adres, kabel, toegangsregel, bedrag van een project of de lijst van collega's op het toestel** (`werk/offline.js:26-27`, `werk/offline.js:44-52`); nooit een pad met `wachtwoord` (`werk/offline.js:42`); een login of wachtwoord wijzigen wacht nooit (`werk/offline.js:288`).
- **`/api/` komt nooit uit de cache van de werker** (`werk/sw.js:4`, `werk/sw.js:29`).
- **Een wachtrij gaat nooit weg onder een ander account:** de app vraagt eerst wie er is (`werk/offline.js:370-373`) en de server weigert een ander account met 409 (`server.mjs:1142-1145`).
- **Er gaat niets stil verloren:** een mislukt item blijft met de hele inhoud staan tot de gebruiker het weggooit (`werk/offline.js:20`, `werk/scherm.js:160-170`); een botsing verdwijnt alleen als elke keuze Hun versie is (`werk/offline.js:89-94`).
- **Zonder verbinding wordt niets weggehaald;** opruimen gebeurt alleen aan het eind van een ronde met verbinding (`werk/offline.js:210-211`, `werk/offline.js:259-263`).
- **Een regel, geen AI:** offline werken gebruikt geen model (`werk/offline.js:3`).
- **Audit:** de schil schrijft zelf geen audit-acties; wat een route schrijft, staat bij die route.
- **Toegankelijkheid:** een skip-link, `aria-current` op het actieve scherm, iconen met `aria-hidden`, kaarten die met Enter of spatie openen (`werk/werk.html:413`, `werk/scherm.js:4997`, `werk/scherm.js:41`, `werk/scherm.js:1756`); volgens het commentaar geen autofocus bij openen, tikdoelen van 44 px en velden van 16 px (`werk/scherm.js:6`).
