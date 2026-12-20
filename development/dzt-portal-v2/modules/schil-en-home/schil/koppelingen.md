# Schil: koppelingen

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De namen van de modules komen uit [aanpak/indeling.md](../../../aanpak/indeling.md).

## Wat andere modules van de schil gebruiken

| Wat | Wie gebruikt het | Vindplaats |
|---|---|---|
| `dzt-schil.js` als eerste script van de pagina | 22 HTML-bestanden (telling met zoeken), waaronder `index.html` (command), `portaal/portaal.html` (home), `werk/werk.html` (werk-scherm), `urenapp/urenapp.html` (uren), `learning.html` (learning), `sales/sales.html` (offertes), `salesapp/salesapp.html` (kansen), `marketing/marketing.html` en `content/content.html` (marketing-en-content), `mailclient/mail.html` (mail-kern), `klantportaal/mijn.html` en `klantportaal/login.html` (klantportaal), `login.html` en `eigenaarslot/slot.html` (identiteit). Niet in `kantoorscherm/scherm.html`, `oplevering/akkoord.html` en `webofferte/link.html` | zoeken op `dzt-schil.js` in de HTML-bestanden |
| `dzt-app.css` | 25 HTML-bestanden (telling met zoeken) | zoeken op `dzt-app.css` in de HTML-bestanden |
| `h`, `vul`, `toast`, `api`, `dztApi` | elke schil; Command, Werk en Uren zetten een eigen `api` eroverheen | `dzt-schil.js:49-51`, `dzt-schil.js:471-473` |
| `dztOffline` | home (`portaal/portaal.js`), learning (`learning.js`), werk-scherm (`werk/scherm.js`), uren (`urenapp/urenapp.js`), command (`app.js`) | `portaal/toets.mjs:397-401`, `portaal/toets.mjs:444-445` |
| `dztSchilwerker` | home (`portaal/sw.js:28-29`), learning (`learning/sw.js:9-10`) | idem |
| `dztBevestig`, `dztVraagTekst` | `sales/schermen.js`, `content/scherm.js`, `werk/scherm.js` | zoeken op `dztBevestig` |
| `dztAvatar` | `portaal/portaal.js`, `werk/scherm.js` | zoeken op `dztAvatar` |
| `dztKleur` | `salesapp/salesapp.js`, `sales/schermen.js`, `urenapp/urenapp.js`, `werk/scherm.js`, `orders/scherm.js` | zoeken op `dztKleur` |
| `data-tel` (getallen die oplopen) | `app.js`, `salesapp/salesapp.js`, `portaal/portaal.js`, `urenapp/urenapp.js`, `werk/scherm.js` | zoeken op `data-tel` |
| `dztDatum`, `dztTicket`, `dztFbFase`, `dztSecties`, `dztFeedback`, `dztZoek` | home (`portaal/portaal.js`) | zoeken op de namen |
| `dztCheckin` | home (`portaal/portaal.js`), uren (`urenapp/urenapp.js`) | `dzt-schil.js:836` |
| `mailHtml`, `mailTekst` uit `huisstijl/mail.mjs` | beveiliging (`beveiliging/melding.mjs:14`); `CLAUDE.md:3754` en `CLAUDE.md:3765` noemen ook mails van care | `beveiliging/melding.mjs:14` |
| De iconen `/icoon-180.png`, `/icoon-192.png`, `/icoon-512.png` | de manifesten en pagina's van de andere schillen | `server.mjs:235`, `server.mjs:241`, `server.mjs:251`, `server.mjs:257` |
| `care/rapport.css` als vaste kopie in `huisstijl/bron.json` | care; de schil bewaakt alleen de sha256 | `huisstijl/bron.json:23-25` |

## Wat de schil van andere modules gebruikt

| Wat | Van welke module | Vindplaats |
|---|---|---|
| `GET /api/ik` (rechten, rol, schakelaars, `portaal_offline`) | identiteit en server | `dzt-schil.js:717`, `dzt-schil.js:1315`, `server.mjs:664` |
| `GET /api/profiel`, `GET /api/profielen`, `GET /api/profielfoto/:id` | profiel-en-team | `dzt-schil.js:715`, `dzt-schil.js:1263`, `dzt-schil.js:598` |
| `GET` en `POST /api/feedback`, `POST /api/feedbackantwoord` | kantoor-hulp | `dzt-schil.js:739`, `dzt-schil.js:750`, `dzt-schil.js:774`, `dzt-schil.js:790`, `dzt-schil.js:818` |
| `GET /api/zoek` | zoeken-en-inbox | `dzt-schil.js:1229` |
| `POST /api/vraagdzt`, `POST /api/vraagdzt/:id/ai`, `POST /api/vraagdztduim`, `POST /api/vraagdztregel` | assistent-en-gesprek | `dzt-schil.js:1154`, `dzt-schil.js:1170`, `dzt-schil.js:1176`, `dzt-schil.js:1187` |
| `GET /api/lijsten`, `GET /api/werk?filter=mijn`, `POST /api/werk`, `GET /api/werkklant/:id/logo` | service (en de lijsten van de server) | `dzt-schil.js:518`, `dzt-schil.js:559`, `dzt-schil.js:1098` |
| `GET /api/v1/mailboxes`, `GET /api/v1/inbox` | mail-kern | `dzt-schil.js:709-710` |
| `GET /api/chat` | chat-en-teambord | `dzt-schil.js:724` |
| `GET /api/volgende` | home | `dzt-schil.js:1025` |
| `GET /api/learningkennis`, `GET /api/learningkennisbeeld` | learning | `dzt-schil.js:246`, `dzt-schil.js:381` |
| `/werk-offline.js` (`window.OFFLINE`), `/uren-offline.js` (`window.UrenOffline`) | werk-scherm, uren | `dzt-schil.js:414-415` |
| `/opslot.js` | identiteit | `dzt-schil.js:359` |
| `window.dztGesprekken`, `window.dztGesprekTeller`, de klassen `inbox-knop` en `inbox-teller` | `inbox.js` (zoeken-en-inbox volgens de omschrijving in de indeling; de toewijzing van het bestand zelf is niet nagezocht) | `dzt-schil.js:998-1001` |
| `eis`, `inKring`, `isId`, `mag`, `audit` | server (`hulp.mjs`) | `huisstijl/routes.mjs:19` |
| `maakPdf`, `ASSETS`, `POPPINS` | facturen (`factuur_pdf.mjs`) | `huisstijl/routes.mjs:20` |
| `PYTHON` | offertes (`sales.mjs`) | `huisstijl/routes.mjs:21` |
| `LEVERANCIERS` | kantoor (`kantoor/leveranciers.mjs`) | `huisstijl/routes.mjs:22` |
| `esc` | project-documenten of projecten (`werk/projectdoc-rapport.mjs`) | `huisstijl/document.mjs:15`, `huisstijl/mail.mjs:11` |
| PyMuPDF in `offertekit/pylib` en het logo in `offertekit/assets` | offertes | `huisstijl/controle.py:18`, `huisstijl/routes.mjs:29`, `iconen/maak-iconen.py:2` |
| De registratie van de routes en van de statische bestanden | server (`server.mjs`) | `server.mjs:170`, `server.mjs:930`, `server.mjs:1195`, `server.mjs:1202-1207`, `server.mjs:1326` |
| `scripts/uren.mjs` zet `portaal.offline` en de vlag per account | uitrol-en-bewaking | `scripts/uren.mjs:10-13`, `scripts/uren.mjs:54-64` |

## Getoonde schermen van andere modules

Het portaalmenu linkt naar schermen van andere modules; de schil toont ze niet zelf. De doelen staan in `MODULES` (`dzt-schil.js:664-691`): `/` en de hashes van Home (home), `/urenapp` (uren, ritten-en-reiskosten), `/werk#mijn`, `/werk#projecten`, `/werk#dev` en `/werk#chat` (service, projecten, chat-en-teambord), `/salesapp` (kansen), `/sales` (offertes, orders, facturen, bedrijf), `/marketing` (marketing-en-content), `/mail` (mail-kern), `/learning` (learning) en `/command#...` (command en de onderdelen van de eigenaar). De knop Mijn taken linkt naar `/tekst` (vandaag-en-dag, `dzt-schil.js:1013`).

## Extern

- De repo `dz-technologies-dev/dzt-style` op GitHub is de bron van de vaste kopieën (`huisstijl/bron.json:2-4`). De server haalt daar niets op: `huisstijl/bijwerken.mjs` leest alleen een lokale map (`huisstijl/bijwerken.mjs:11`).
- De mail in huisstijl verwijst naar een logo op de host van het klantportaal en bevat een vast e-mailadres en webadres van het bedrijf (`huisstijl/mail.mjs:14`, `huisstijl/mail.mjs:69-70`; adressen niet overgenomen). De module verstuurt zelf geen mail.
- De PDF komt uit Chrome via `maakPdf` van `factuur_pdf.mjs` (`huisstijl/routes.mjs:6-7`, `huisstijl/routes.mjs:20`); dat bestand is niet gelezen.
- De deelknop gebruikt het deelmenu of het klembord van het toestel (`dzt-schil.js:614-615`); er gaat niets naar een dienst.

## Claude (MCP)

De drie tools staan in `urenmcp/mcp.mjs` (module uren-mcp) en roepen de routes van deze module in het proces aan.

| Tool | Route | Vindplaats |
|---|---|---|
| `huisstijl_lezen` | `GET /api/huisstijl` | `urenmcp/mcp.mjs:1031-1034`, `urenmcp/mcp.mjs:1481-1485` |
| `document_maken` | `POST /api/stijldocumenten`, met `via_claude: true` en `opdracht_id` als sleutel | `urenmcp/mcp.mjs:1035-1045`, `urenmcp/mcp.mjs:1486` |
| `mail_opmaken` | `POST /api/stijlmail` | `urenmcp/mcp.mjs:1046-1050`, `urenmcp/mcp.mjs:1512` |

De groep `stijl` staat achter `uren.mcp` en `mcp.stijl`; het recht van de groep is voor iedereen waar en de route zelf weigert wie buiten de kring valt (`urenmcp/mcp.mjs:70`, `urenmcp/mcp.mjs:77`, `urenmcp/mcp.mjs:127-131`, `huisstijl/routes.mjs:69`). De tool zet een naam of id van een klant om naar `klant_id` (`urenmcp/mcp.mjs:1037`, `urenmcp/mcp.mjs:1048`). Het antwoord van `document_maken` geeft een link naar de PDF op de host van het portaal (`urenmcp/mcp.mjs:85`, `urenmcp/mcp.mjs:1041`).
