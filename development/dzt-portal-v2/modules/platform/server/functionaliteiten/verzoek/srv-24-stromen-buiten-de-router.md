# SRV-24 Aangemelde verzoeken buiten de routetabel

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een aantal aangemelde verzoeken gaat niet via de routetabel en de mutatielaag maar rechtstreeks naar een module, omdat het een open verbinding, ruwe bytes of een eigen stelsel van routes is.
- **Stand in v1:** aan.
- **Wie:** aangemelde gebruikers; elke module toetst zelf de rechten.
- **Schermen:** geen scherm van deze module.
- **Routes, functie of taak:**

| Pad | Wat de server doet | Module | Vindplaats |
|---|---|---|---|
| `GET /offerte-sw.js` | alleen voor de rol `klant` de servicewerker, anders 404 | klantportaal | `server.mjs:1545-1546` |
| alles onder `/offerte/` | `webofferte.http` met `lees`, `csrf` en `KOPPEN` | klantportaal | `server.mjs:1547` |
| `GET /api/scherm/stroom` | `scherm.stroom`: een open verbinding | assistent-en-gesprek | `server.mjs:1590-1591` |
| `/api/contentdeel/…`, `/api/contentvideo/…` | `content.http`: ruwe bytes en afspelen met Range | marketing-en-content | `server.mjs:1592-1593` |
| alles onder `/api/v1/` | DZT Mail: recht `mail.gebruiken`, CSRF voor alles behalve GET, body tot 65.536 bytes en tot 1.153.434 bytes onder `/api/v1/drafts`, daarna `mail.route` | mail-kern | `server.mjs:1606-1615` |

- **Regels:**
  - Deze verzoeken krijgen geen bon in `command_receipt` van de server en geen beurt in de rij van drie (ze lopen niet via `muteer`).
  - Na een wijzigend verzoek op `/api/v1/` roept de server `openLijst.vergeet()` aan (`server.mjs:1613`).
  - Een antwoord van DZT Mail met status 303 gaat als platte tekst (`server.mjs:1614`).
  - De webofferte staat voor de sloten per rol en adres; alleen de controle van de koppeling staat ervoor (`server.mjs:1541-1547`).
- **Gegevens:** geen tabellen in `server.mjs`.
- **Toets:** per module.
- **Zekerheid:** `[gecontroleerd]` voor het deel in `server.mjs`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Webofferte | `server.mjs:1545-1547` |
| Scherm-kanaal en content | `server.mjs:1591-1593` |
| DZT Mail | `server.mjs:1607-1615` |
