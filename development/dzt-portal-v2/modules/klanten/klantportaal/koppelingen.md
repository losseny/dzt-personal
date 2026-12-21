# Klantportaal: koppelingen

**Module:** [Klantportaal](klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules: wat deze module gebruikt

- **Server** (`server`): de routes komen binnen via `maakKlantportaalRoutes`, `webofferte.routes` en `offertelink.routes` (`server.mjs:935-937`); de login, de upload, de persoonlijke link en de webpagina buiten de router (`server.mjs:1311-1314`, `server.mjs:1346-1392`, `server.mjs:1484-1492`, `server.mjs:1543-1547`); de statische bestanden (`server.mjs:1236-1237`); `muteer` en `ZONDER_BON` (`server.mjs:1116`, `server.mjs:1137`); de limiet per IP (`server.mjs:1266-1273`).
- **Identiteit** (`identiteit`): het tweede slot per rol (`server.mjs:357-358`, `server.mjs:1566-1570`); `koekjes` uit `google-login.mjs` (`klantportaal/login.mjs:33`, `webofferte/link.mjs:16`). Andersom: het slot van de eigenaar gebruikt `keurTotp`, `nieuwGeheim`, `normHerstel` en de WebAuthn-controle van deze module (`eigenaarslot/slot.mjs:24-25`).
- **Service en Projecten** (`service`, `projecten`): `maakTicket` uit `werk/routes.mjs` voor vraag, akkoord en de melding van de webofferte (`klantportaal/routes.mjs:483`, `klantportaal/routes.mjs:552`, `webofferte/webofferte.mjs:351`); `volgendeVervaldag` uit `werk/kern.mjs` (`klantportaal/routes.mjs:19`). Het team schrijft een bericht aan de klant bij een ticket als `werkbericht` van soort `portaal` (`werk/routes.mjs:609`) en zet de actiehouder bij de klant (`werk/projecten.mjs:877-881`).
- **Projectdocumenten** (`project-documenten`): `installatieVan`, `modelFoto` uit `werk/projectdoc.mjs` en `rapportHtml` uit `werk/projectdoc-rapport.mjs` (`klantportaal/routes.mjs:23-24`); `projectdoc.voor_klant` wordt daar gezet (`werk/projectdoc.mjs:375-379`).
- **Projectuitvoering** (`project-uitvoering`): `opleveringVoorKlant` (`klantportaal/routes.mjs:22`, `klantportaal/routes.mjs:370`); `samenvatting` en `rijenVan` van de voortgang (`klantportaal/routes.mjs:26-27`, `klantportaal/routes.mjs:365-368`). Het online akkoord op het opleverrapport staat op dezelfde host maar in `oplevering/akkoord.mjs` (`server.mjs:1374-1377`, `server.mjs:1390-1398`).
- **Care** (`care`): `CONTACT` en `careUren` uit `care/rapport.mjs` (`klantportaal/routes.mjs:17`).
- **Beveiliging** (`beveiliging`): `voorKlant` uit `beveiliging/melding.mjs` (`klantportaal/routes.mjs:28`).
- **Financiën**: `OPEN_CENT` uit `bank.mjs` (`klantportaal/routes.mjs:18`); `maakPdf` uit `factuur_pdf.mjs` (`klantportaal/routes.mjs:25`).
- **Offertes** (`offertes`): de PDF en de versies van offertes (`klantportaal/routes.mjs:267-269`, `klantportaal/routes.mjs:446`); de lettertypen en beelden in `offertekit/assets/` (`klantportaal/routes.mjs:87-92`, `webofferte/sjabloon.mjs:10`).
- **Geheimen** (`geheimen-en-koppelingen`): het geheim `smtp-relay` via `leesGeheim` (`server.mjs:1761`); de kluis `maakDocKluis` (`server.mjs:479`, `server.mjs:937`).
- **Achtergrond** (`achtergrond-en-ai`): `ruimOp` ruimt `sessie` en `inlog_fout` op (`achtergrond.mjs:269-276`).
- **De schil**: `/dzt-schil.js` en `/dzt-app.css` (`klantportaal/mijn.html:6`, `klantportaal/login.html:10`); de schil houdt voor `data-klant` de volle stijl (`dzt-schil.js:44-46`).

## Andere modules: wat andere modules van deze gebruiken

- **Klanten** (`klanten`): de klantkaart in Command toont het blok Mijn DZT (klantportaal) voor de eigenaar (`app.js:9156`, `app.js:9160-9239`); de klantkaart van het team gebruikt `SCHERM` en `webHtml` (`klanten/team.mjs:18`).
- **Portaal-schil**: Instellingen, Klanten in My DZT (`portaal/portaal.js:1903-1932`).
- **Offertes** (`offertes`): Sales leest de kaart Webpagina met `webVan` en bevestigt een webakkoord met `webBesluitVoorAkkoord` en `bevestigWebBesluit`; `EIGEN_CONCEPT` (`sales.mjs:32`, `sales.mjs:224`, `sales.mjs:247`, `sales.mjs:272`, `sales.mjs:1119`). De kaart Webpagina roept `webantwoord`, `links`, `intrek` en `meekijker` aan (`sales/schermen.js:138`, `:157`, `:166`, `:180`).
- **Care** en **Projectuitvoering**: `maakMail` en `PORTAAL` uit `klantportaal/klantmail.mjs` (`care/rapport.mjs:25`, `oplevering/akkoord.mjs:21`). `huisstijl/mail.mjs` importeert niets uit deze module; die neemt de opmaak over uit een ander sjabloon (`huisstijl/mail.mjs:2-5`).
- **Mail via de relay**: `stuurViaRelay` wordt gebruikt door `werk/escalatie.mjs:104`, `wachter.mjs:355` en via `klantRelay` door de oplevering, het Care-rapport, de inkoop, de verkoop, de declaraties en AMEX (`server.mjs:485`, `server.mjs:966`, `server.mjs:1973`, `server.mjs:1980`, `server.mjs:2011`, `server.mjs:2029`).
- **Pakbon** en **Voortgang**: `laatsteVersies` toont alleen de nieuwste versie van hun documenten (`pakbon/pakbon.mjs:14`, `pakbon/toets.mjs:116`, `voortgang/toets.mjs:170`).
- **Team-MCP en MCP**: `offerte_webversie` (`mcp-tools.mjs:394`), `offerte_webversie_voorbereiden` en `offerte_webversie_publiceren` (`urenmcp/mcp.mjs:1383`, `urenmcp/mcp.mjs:1389`, `urenmcp/mcp.mjs:1008-1029`).
- **Uitrol en bewaking**: `scripts/klantmail.mjs` beheert de relay en de flag `klantlogin.mail` (`scripts/klantmail.mjs:1-11`); de eigen voordeur (`server.mjs:1793-1805`).

## Extern

- **Google Workspace SMTP-relay** `smtp-relay.gmail.com:587`: de klantmail en de linkcode (`klantportaal/smtp.mjs:13`, `server.mjs:1760-1764`, `server.mjs:480`, `server.mjs:648`). Wat erheen gaat: één ontvanger, onderwerp, tekst en HTML; terug: de SMTP-code.
- **Andere apps met de DZT-login**: een ondertekend bewijs naar het vaste terugadres uit `login_app` (`klantportaal/login.mjs:637-652`); de eerste app staat in `migraties/1215-login-apps.sql:26-27`. Zij halen de publieke sleutel van `/.well-known/dzt-login.json` (`server.mjs:1355`).
- **Pakket `uqr`** voor de QR-code (`klantportaal/login.mjs:31`).
- **Bundels van buiten**: de zip uit `webofferte.py` op een andere machine; de server serveert die met inline script (`webofferte/webofferte.mjs:7-8`, `webofferte/webofferte.mjs:39-42`).

## Claude (MCP)

Deze module heeft geen eigen MCP-tools. De tools die haar routes aanroepen staan hierboven bij Team-MCP en MCP.
