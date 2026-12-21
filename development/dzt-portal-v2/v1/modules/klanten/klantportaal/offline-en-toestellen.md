# Klantportaal: offline en toestellen

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Mijn DZT heeft geen offline kopie en geen wachtrij.** Zonder verbinding toont het scherm een vaste tekst met Try again (`klantportaal/scherm.js:763-767`). Het scherm bewaart niets in `localStorage` of `indexedDB` (gezocht in `klantportaal/*.js`).
- **De webofferte is offline te lezen voor de klant.** De servicewerker `/offerte-sw.js` (scope `/offerte/`) haalt eerst het netwerk en valt terug op de cache `dzt-offerte-1`; nooit `api/` (`webofferte/webofferte.mjs:523-535`). Alleen de rol `klant` krijgt hem (`server.mjs:1545-1546`). Opmerkingen en besluiten gaan alleen online; er is geen wachtrij (`webofferte/webofferte.mjs:531`).
- **Afmelden wist de offertecache.** Sign out haalt alle caches met `dzt-offerte-` van het toestel (`klantportaal/login.js:15-19`).
- **Toestellen die het systeem kent.** Een bekend toestel van de klantlogin (30 dagen, `klant_toestel`) en een toestel met een persoonlijke link (`offerte_link_toestel`); van beide staat alleen de SHA-256 van het cookie in de database (`klantportaal/login.mjs:241-252`, `webofferte/link.mjs:74-80`). De eigenaar wist alle toestellen van een klantaccount met Overal afmelden (`klantportaal/routes.mjs:713`); een nieuwe uitnodiging doet dat ook (`klantportaal/login.mjs:293`). Toestellen van een persoonlijke link vervallen met de link of de geldig-tot-datum (`webofferte/link.mjs:41-42`).
- **Botsing.** Twee akkoorden tegelijk op dezelfde bundel: één wint, de ander krijgt 409 met het record (`webofferte/webofferte.mjs:448-458`). Twee wijzigingen aan een zending: `row_version` geeft 409 (`klantportaal/routes.mjs:620`).
