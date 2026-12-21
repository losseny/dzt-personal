# Mail-kern: koppelingen

**Module:** [Mail-kern](mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

### Wat Mail-kern van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| mail-weging-en-concepten | De weging (`mail_weging`, `ITEM_BEANTWOORD`, `DAG_MAX`, `DAGEN`, `echteDag`), mailacties (`lijktPrive`, `datumUitZin`, `AUTO_AFZENDER`), concepten (`maakConcepten`, `verseConcept`, `EMAIL`), de conceptopdracht, de stapel, Verstuur, Verwijder, naar Gmail, Je wacht op (`wachtLijst`), stille zaken, de adrescontrole en momenten | `mail/routes.mjs:18-43`, `mail/werklijst.mjs:14-28`, `mail/filter.mjs:7`, `mail/regeltabel.mjs:11-12`, `gmail.mjs:20-22` |
| mail-naar-werk | Koppelregel (`koppelVoorstel`, `naZijnKeuze`), projectvoorstel, planblok en werkblok, de todo's (`maakOngedaan`) | `mail/routes.mjs:19`, `mail/routes.mjs:36`, `mail/routes.mjs:41-42`, `mail/werk.mjs:21`, `mail/werklijst.mjs:19`, `mail/werklijst.mjs:24` |
| Uren | `uurInvoer` voor uren op een gesprek | `mail/werk.mjs:17`, `mail/werk.mjs:115` |
| Werk en Service | `portaalLeest`, `zoekWerk`, `STATUS_NAAM`; de storingsherkenning voor monitoringmails | `mail/werk.mjs:19-20`, `mail/werklijst.mjs:341` |
| Kantoor | `vervalZaak` na Klaar; `LEVERANCIERS` voor de regeltabel | `mail/routes.mjs:151`, `mail/regeltabel.mjs:10` |
| Klanten en documenten | `pdfNaam` voor een rapport als bijlage | `mail/routes.mjs:22`, `mail/routes.mjs:852` |
| Orders | `bijBestelling` na Zet in Gmail | `mail/routes.mjs:23`, `mail/routes.mjs:873` |
| Zoeken | `DOC`, `zoekVraag` voor zoeken in de lijst | `mail/routes.mjs:44`, `mail/routes.mjs:141-143`, `mail/routes.mjs:235` |
| Push | `keurInschrijving` | `mail/routes.mjs:35` |
| Achtergrond | `legVast` voor de uitkomst van een losgelaten opdracht | `mail/routes.mjs:25-30` |
| Ketens | `sluitTodos` via `naKlaar`; Pak op als keten (`/api/ketens`) | `server.mjs:462-465`, `app.js:4196-4201`, `app.js:5525` |
| Agenda en Google | `agenda` (lezen), `potlood` (Plan in agenda, werkblok), de toestemming via `/api/agendakoppeling`, `toegang` en `SOORTEN` uit `drive.mjs` en `agenda.mjs` | `server.mjs:466`, `mail/werklijst.mjs:259-262`, `mail/werklijst.mjs:293`, `app.js:4323-4363`, `gmail.mjs:15-16` |
| Huisstijl en Care | `HANDTEKENING_HTML`, `HANDTEKENING_TEKST`, `HANDTEKENING_PLEK` | `gmail.mjs:18-19` |
| Projecten | `/api/werkprojecten` in het losse venster | `mailclient/scherm.js:113` |
| Reis en Voorbereiding | `REIS_ONDERWERP` en `REIS_AFZENDER` voor het tekstherstel met `--bijlagen` (MLK-55) | `scripts/mail-tekstherstel.mjs:34-35`, `dag/routes.mjs:151-153` |

### Wat andere modules van Mail-kern gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| Open en Vandaag | `mail.route` als bron voor Open | `server.mjs:605-611` |
| Sales | `GET /api/v1/concepten` via `mail.route` | `server.mjs:1001` |
| Fit, Kantoor en anderen | `mail.actor` en `mail.route` | `server.mjs:1010-1011`, `server.mjs:1057-1059`, `server.mjs:2050` |
| Assistent (briefing) | `GET /api/v1/inbox` via `mail.route` | `server.mjs:1669` |
| Kleine to-do's | `laatsteVanHem` | `server.mjs:601`, `mail/werklijst.mjs:546` |
| Service | `supportConcept`, `supportConceptBestaat`, `support_bericht` | `mail/gmail/index.mjs:586-600`, `mail/gmail/index.mjs:185-204` |
| Reis en Voorbereiding | `bijlage`, `knopTekst`, `delenVers` van de sync-integratie | `mail/gmail/index.mjs:554-580` |
| Inkoop en facturen | `factuurLabel`, `draadInkomend`; de tweede Gmail-koppeling (`pdfDelen`, `zoekGesprekken`, `kop`, `volgConcept`) | `mail/gmail/index.mjs:480-513`, `gmail.mjs:219-271`, `gmail.mjs:280` |
| Offertes en facturen | `concept`, `conceptBestaat`, `zoekVerzonden`, `bijlage`, `volgConcept` | `gmail.mjs:152-214`, `gmail.mjs:280` |
| Mail-weging-en-concepten | `parseAddressList`, `htmlToText` uit de normalisatie; `bouwBericht` en de compose-koppeling | `gmail.mjs:21`, `gmail.mjs:97` |
| Project en klantkaart | `GET /api/v1/projectmail/:id`, `GET /api/v1/klantmail/:id` | `mail/routes.mjs:475` |
| Mail-weging-en-concepten | `cc-datum.js` (`mail/acties.mjs` en `mail/cc-dagzin.js` gebruiken het; `mail/cc-dagzin.js` hoort sinds 21 december 2026 bij mail-weging-en-concepten) | `mail/acties.mjs:15`, `mail/cc-dagzin.js:3` |
| Beheerscript | `vraagVerzonden`, `synchroniseerHandtekening`, de vlaggen | `scripts/mail.mjs:61-95`, `scripts/mail.mjs:170-177` |
| Beheerscript tekstherstel (MLK-55) | `normalizeGmailMessage`, `GmailError`, `maakGmail` met `metLezer` en daarmee `lezer` | `scripts/mail-tekstherstel.mjs:14-15`, `scripts/mail-tekstherstel.mjs:75`, `scripts/mail-tekstherstel.mjs:79`, `mail/gmail/index.mjs:536-539` |

### Gedeelde tabellen

`mail_threads`, `mail_messages`, `mailboxes` en `mailbox_grants` worden door veel modules gelezen (zie [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md): onder meer dag, inkoop, kantoor, ketens, klanten, orders, po, scherm, vandaag, werk, zoek). `mail_werkitem` en `mail_bak` worden ook door de weging geschreven.

### Schermen van andere modules in de schermen van Mail-kern

- In het gesprek: Pak op als keten (Ketens), AI-concept en de mailacties (mail-weging-en-concepten) (`app.js:4115-4122`, `app.js:4196-4215`).
- In de werklijst: concepten, potlood, werkblok, Kantoor-vragen (`app.js:5839`, `app.js:6005`), Ketens (`app.js:5525`).
- In de instellingen: de handtekening (`handtekeningFormulier`, `app.js:5056`), potlood en Verstuur (`app.js:4323-4363`).
- De mailtabs tonen ook Concepten (`app.js:3346`).

## Extern

| Dienst | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| Google OAuth (`accounts.google.com`, `oauth2.googleapis.com`) | Autorisatie met PKCE, codewissel, verversen, intrekken | Tokens en verleende scopes | `mail/gmail/index.mjs:59-62`, `mail/gmail/client.mjs:87-94` |
| Gmail API (`gmail.googleapis.com`), sync-integratie | `profile`, `messages`, `history`, `labels`, `messages/batchModify`, `threads`, `attachments`, `drafts` (support) | Berichten, labels, history-id, concept-id | `mail/gmail/client.mjs:78-168` |
| Gmail API, tweede koppeling | `drafts`, `drafts.update`, `messages`, `attachments`, `settings/sendAs`, upload van een concept | Concepten, bericht-id's, bijlagen, de handtekening | `gmail.mjs:84-271` |
| Linear (`api.linear.app/graphql`) | Eén issue opvragen op sleutel, alleen lezen | Id, sleutel, titel, url, stand | `mail/werk.mjs:24`, `mail/werk.mjs:37-57` |

## Claude (MCP)

| Tool | Route | Vindplaats |
|---|---|---|
| `mail_zoeken` | `GET /api/v1/koppeling/zoek` | `mcp-tools.mjs:283-290` |
| `gesprek_lezen` | `GET /api/v1/koppeling/gesprek/:id` | `mcp-tools.mjs:292-296` |
| `gesprek_koppelen` | `POST /api/v1/koppeling/gesprek/:id/project` | `mcp-tools.mjs:298-302` |

Andere MCP-tools gebruiken ook `/api/v1/` (`concept_maken` en de conceptenstapel, `mcp-tools.mjs:128-188`; een laatste maildatum bij een klant, `mcp-tools.mjs:253`); die horen bij mail-weging-en-concepten en Klanten.
