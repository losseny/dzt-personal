# Inkoop: koppelingen

**Module:** [Inkoop](inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat Inkoop van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| `server` | `audit`, `eis`, `isDatum`, `mag`, `vlag` uit `hulp.mjs`; de routes worden ingehaakt met `EIGENAAR`, `gmail` en `mailGmail` | `inkoop/inkoop.mjs:8`, `inkoop/exact.mjs:18`, `server.mjs:944` |
| `identiteit` (sloten in `server.mjs`) | `GELD_RECHT`, het portaalslot voor de eigenaar, het tweede slot, `agentMag` | `server.mjs:301`, `server.mjs:321-322`, `server.mjs:524`, `server.mjs:1530-1549` |
| `achtergrond-en-ai` | `elke` en de lijst `SOORT` | `server.mjs:1965`, `server.mjs:1972`, `achtergrond.mjs:47` |
| `mail-weging-en-concepten` | `lijktPrive` en `WOORDTOETS` voor de keuring; de mailactieronde roept de haak aan; de sleutel `inkoopfactuur` in `mail_actie_beleid`; het commando `npm run mail -- acties` | `inkoop/inkoop.mjs:9`, `mail/acties.mjs:86`, `mail/acties.mjs:112`, `mail/acties.mjs:330-335`, `scripts/mail.mjs:118-119` |
| `mail-kern` | `gmail.mjs` (eigen Gmail van de eigenaar): `zoekGesprekken`, `kop`, `pdfDelen`. `mail/gmail/` (DZT Mail): `bijlage`, `factuurLabel`, `draadInkomend`; de mailtabellen | `gmail.mjs:219`, `gmail.mjs:249`, `gmail.mjs:260`; `inkoop/inkoop.mjs:425`; `inkoop/exact.mjs:151-154` |
| `mail-naar-werk` | `FACTUURLABEL` (de naam van het onbetaald-label) uit `mail/notion-todo.mjs` | `inkoop/exact.mjs:19`, `mail/notion-todo.mjs:28` |
| `vandaag-en-dag` | `bestandSoort` uit `dag/routes.mjs` voor de bijlage | `inkoop/inkoop.mjs:10`, `inkoop/inkoop.mjs:430` |
| `orders-en-po` | `pdfTekst` uit `po/po.mjs` om tekst uit een PDF te halen | `inkoop/inkoop.mjs:187`, `server.mjs:1974` |
| `klantportaal` | De Workspace-relay (`stuurViaRelay` in `klantportaal/smtp.mjs`) via `klantRelay` | `server.mjs:1760-1764`, `inkoop/toets.mjs:395` |
| `facturen` | De bedrijfsgegevens (`instelling` `bedrijf`) als terugval voor het eigen IBAN; de tabellen `factuur` en `factuur_mail` voor INK-22 | `inkoop/inkoop.mjs:40`, `inkoop/exact.mjs:195-199` |
| `projecten` en `klanten` | De tabellen `project` en `klant` | `inkoop/inkoop.mjs:32`, `inkoop/inkoop.mjs:250` |
| `facturen` en `bank-en-amex` (schermen) | Het scherm Inkoop staat in `sales/schermen.js` en gebruikt `geldTabs`, `venster`, `eur`, `leesBedrag`, `centInvoer`, `meldWerk` | `sales/schermen.js:1793`, `sales/schermen.js:1656` |

## Wat andere modules van Inkoop gebruiken

| Module | Wat | Vindplaats |
|---|---|---|
| `facturen` | Het hoofdscherm Geld leest `GET /api/inkoop` voor de tegel "Inkoop: te betalen" en de regel over vervallen inkoopfacturen. De verzending van verkoopfacturen naar Exact (`verkoopRonde`) staat in deze module (INK-22); `factuur_exact` wordt in Facturen getoond | `sales/schermen.js:1046-1067`, `sales/schermen.js:1355` |
| `bank-en-amex` | `ibanGeldig`, `normIban`, `pain001` en `betaalInstelling` voor de AMEX-vergoeding | `amex/amex.mjs:12-13`, `amex/amex.mjs:482-488` |
| `regels-en-ketens` | De regel `inkoop_verval`: open inkoopfacturen die binnen een aantal dagen vervallen of te laat zijn, met link `#inkoop` | `regels/routes.mjs:44-46`, `regels/kern.mjs:93-106` |
| `prive` (Financiën) | Open inkoopfacturen van de eerste entiteit tellen als "te betalen" | `financien/routes.mjs:105-108`, `financien/kern.mjs:367-383` |
| `home` | Financiën kort op Home toont "Nog te betalen" uit die telling | `portaal/portaal.js:187` |
| `projecten` | Het vak Inkoop op de projectpagina (INK-19) | `werk/scherm.js:2247`, `werk/scherm.js:3666-3677` |
| `klanten` | Afzenderdomeinen van inkoopfacturen tellen als leverancier bij een nieuwe klant | `klanten/nieuw.mjs:95-96` |
| `mail-naar-werk` | Koppelregels: een gesprek met een inkoopfactuur op een project | `mail/koppelregel.mjs:93` |
| `uitrol-en-bewaking` | `scripts/proef.mjs` zet proefrijen in `inkoopfactuur` en `inkoop_leverancier` | `scripts/proef.mjs:86-100` |

## Extern

| Dienst | Wat gaat erheen | Wat komt terug | Vindplaats |
|---|---|---|---|
| Gmail (eigen koppeling van de eigenaar, `gmail.mjs`) | Zoekopdrachten op twee labels; kopregels; PDF-delen ophalen. Alleen lezen | Bericht- en gesprek-ids, afzender, onderwerp, datum, PDF-bytes | `inkoop/inkoop.mjs:120`, `inkoop/inkoop.mjs:138`, `inkoop/inkoop.mjs:194`, `inkoop/exact.mjs:87`, `inkoop/exact.mjs:93` |
| Gmail via DZT Mail (`mail/gmail/`) | Bijlage ophalen; twee labels op de inkomende berichten van een gesprek weghalen of erbij zetten | De bijlage; `bevestigd` of een code | `inkoop/inkoop.mjs:425`, `inkoop/exact.mjs:151-154` |
| Exact Online (via de Workspace-relay, SMTP) | Een mail met de factuur-PDF en een vaste tekst aan het inkoop- of verkoopadres | `geaccepteerd`, `mislukt` of `onbekend` van de relay | `inkoop/exact.mjs:99`, `inkoop/exact.mjs:219` |
| De bank | Niets rechtstreeks: de eigenaar downloadt het pain.001-bestand en uploadt het zelf | | `inkoop/batch.mjs:3` |

## Claude (MCP)

Geen MCP-tools: in `urenmcp/mcp.mjs` komen alleen tools voor inkooporders voor (module `orders-en-po`), geen voor inkoopfacturen. De
koppeling (agent) komt niet bij de routes (`inkoop/inkoop.mjs:239-240`, `inkoop/inkoop.mjs:243`).
