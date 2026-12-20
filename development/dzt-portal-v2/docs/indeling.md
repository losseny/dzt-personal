# Indeling: van mappen naar moduledocumenten

> **Status:** voorstel (Claude, 20 december 2026), nog niet besloten door Losseny.

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Waarom dit bestand bestaat:** de repo heeft 92 mappen op het hoogste niveau en 109 losse bestanden in de hoofdmap
([inventaris/01-modules.md](inventaris/01-modules.md)). Een functionaliteit loopt vaak over meer dan één map: Uren staat in `uren.mjs`,
`urenimport.mjs` en `urenapp/`. Dit bestand verdeelt elke map en elk los bestand over een moduledocument, zodat niets twee keer en
niets nul keer wordt beschreven.

**Hoe gemaakt:** op de naam van de map, de kop van het grootste bestand in de map en het menu van het portaal
(`dzt-schil.js:664`, de lijst `MODULES` met de groepen Werk, Sales, Bedrijf, Communicatie, Team en Privé). Niet elk bestand is
gelezen: een toewijzing kan bij het schrijven van het moduledocument nog verschuiven. Wat dan verschuift, wordt hier bijgewerkt.

**Controle op volledigheid:** het commando onderaan toont elke map en elk los bestand dat hier niet in staat.

## Domeinen en moduledocumenten

Elke regel is één moduledocument in `modules/`. De volgorde is niet de volgorde van het werk.

### A. Platform

| Document | Mappen | Losse bestanden |
|---|---|---|
| `platform-server.md` (de server, hosts, statische bestanden, de router) | | `server.mjs`, `hulp.mjs`, `db.mjs`, `package.json`, `package-lock.json`, `.nvmrc`, `.gitignore` |
| `platform-identiteit.md` (inloggen, rollen, rechten, het tweede slot) | `eigenaarslot/` | `access.mjs`, `google-login.mjs`, `login.html`, `opslot.js` |
| `platform-achtergrond-en-ai.md` (achtergrondtaken, de AI-route, het privacyfilter, push) | | `achtergrond.mjs`, `ai-route.mjs`, `privacyfilter.mjs`, `push.mjs` |
| `platform-geheimen-en-koppelingen.md` (de geheimenstore, sleutels, Notion-koppeling, Drive) | | `geheimen.mjs`, `koppeling.mjs`, `drive.mjs`, `sleutel-backup.mjs`, `sleutel-drive-amex.mjs`, `sleutel-drive-docmap.mjs`, `sleutel-drive-lezen.mjs`, `sleutel-drive.mjs`, `sleutel-harvest.mjs`, `sleutel-notion-schrijven.mjs`, `sleutel-notion.mjs`, `sleutel-openai.mjs`, `sleutel-routes.mjs` |
| `platform-uitrol-en-bewaking.md` (starten, uitrollen, terugrollen, back-up, de wachter, de voordeur) | `voordeur/`, `scripts/`, `.github/` | `herstart.mjs`, `uitrol.mjs`, `uitrol-toets.mjs`, `wachter.mjs`, `wachter-toets.mjs`, `setup.mjs`, `backup.mjs`, `herstelproef.mjs`, `productieslot.mjs`, `productieslot-toets.mjs` |
| `platform-toetsen-en-poorten.md` (de toetsketen, de bouwpoort, de SQL-poort) | | `toets.mjs`, `toets-keten.mjs`, `toets-slot.mjs`, `toetsdb.mjs`, `bouwpoort.mjs`, `bouwpoort.json`, `sql-poort.mjs`, `sql-poort.json` |
| `platform-datamodel.md` (de migraties en het datamodel als geheel) | `migraties/` | |
| `platform-beveiliging.md` (de securitybot) | `beveiliging/` | |
| `platform-samenwerking.md` (werkregels voor Claude en Codex, releases, bestaande documentatie) | `codex/`, `releases/`, `docs/` | `CLAUDE.md`, `AGENTS.md` |

### B. Schil en Home

| Document | Mappen | Losse bestanden |
|---|---|---|
| `schil.md` (de gedeelde schil: menu, thema, offline-hulp, stijl) | `iconen/`, `huisstijl/` | `dzt-schil.js`, `schilwerker.js`, `dzt-app.css`, `manifest.json` |
| `home.md` (Home in het portaal, dashboard per sectie, Volgende, kies je dashboard) | `portaal/`, `sectie/`, `volgende/`, `kies/` | |
| `zoeken-en-inbox.md` (zoeken door alle modules, de inbox, eigen todo's) | `zoek/`, `inbox/`, `eigentodo/` | |
| `profiel-en-team.md` (profiel, Team, Wie is waar, het kantoorscherm, punten en seizoen) | `profiel/`, `team/`, `wieiswaar/`, `kantoorscherm/`, `seizoen/` | |

### C. Uren en reizen

| Document | Mappen | Losse bestanden |
|---|---|---|
| `uren.md` (uren schrijven, weken, indienen en goedkeuren, de Uren-app) **proefmodule** | `urenapp/` | `uren.mjs`, `urenimport.mjs`, `toets-uren-reis-agenda.mjs` |
| `uren-mcp.md` (de Team-MCP voor uren en de andere groepen tools) | `urenmcp/` | |
| `ritten-en-reiskosten.md` | `ritten/` | `ritten.mjs`, `ritnalopen.mjs`, `vertrekadres.mjs`, `reiskosten.mjs`, `reiskosten-toets.mjs`, `adresteller.mjs` |
| `declaraties.md` | `declaraties/` | `declaraties.mjs` |
| `verlof.md` | `verlof/` | |
| `payroll.md` | `payroll/` | |
| `harvest-en-overstap.md` (de import uit Harvest en de overstap) | | `harvest.mjs`, `overstap.mjs` |

### D. Werk (Service, Projecten, Dev)

| Document | Mappen | Losse bestanden |
|---|---|---|
| `werk.md` (tickets, projecten, taken, het Dev-bord, de mailronde naar taken) | `werk/`, `klus/`, `triage/` | |
| `project-documenten.md` (documenten per project, de documentatiemap in Drive, Neryx-documentatie) | `documenten/`, `docmap/`, `neryx/` | |
| `project-uitvoering.md` (voortgang, scope en levering, oplevering, pakbonnen, Onderweg en Binnen, licenties) | `voortgang/`, `scope/`, `oplevering/`, `pakbon/`, `ontvangst/`, `licentie/` | |
| `verslag-en-opnames.md` (van meeting naar verslag, de Wispr-lezer, stemnotities, de idee-recorder) | `verslag/`, `wispr/`, `stemnotitie/`, `idee/` | |

### E. Klanten

| Document | Mappen | Losse bestanden |
|---|---|---|
| `klanten.md` (klantprofielen, klantkaart, klantdocumenten, nieuwe klant) | `klanten/` | |
| `care.md` (Care en het Care-rapport) | `care/` | `care.mjs` |
| `klantportaal.md` (Mijn DZT, de klantlogin, de offerte als webpagina) | `klantportaal/`, `webofferte/` | |
| `rinkel.md` (wie belt er) | `rinkel/` | |

### F. Sales

| Document | Mappen | Losse bestanden |
|---|---|---|
| `sales-kansen.md` (Deals, kansen, Vandaag, opvolgen, acquisitie, aanvragen van de website) | `salesapp/`, `salesdb/`, `opvolgen/`, `acquisitie/`, `webaanvraag/` | |
| `offertes.md` (offertes maken, importeren, de PDF, producten, termijnen, voorwaarden) | `sales/`, `offertekit/`, `voorwaarden/` | `sales.mjs`, `offerte-hoofdstuk.mjs`, `offerte-lang.mjs`, `offerte-regels.mjs`, `offerte-uit-mail.mjs`, `offerte_lees.py`, `offerte_pdf.py`, `offertestatus.js`, `offertestatus-toets.mjs`, `producten.mjs`, `producten-notion.mjs`, `termijnen.mjs`, `termijnen-toets.mjs`, `rekenaar.js`, `rekenaar-toets.mjs`, `voorstel-toets.mjs`, `toets-offerte-uit-mail.mjs`, `toets-offerteimport.mjs` |
| `orders-en-po.md` (het orderoverzicht, PO binnen, inkooporders) | `orders/`, `po/`, `inkooporder/` | |

### G. Geld

| Document | Mappen | Losse bestanden |
|---|---|---|
| `facturen.md` (facturen, de factuur-PDF, geld als eenheid) | | `facturen.mjs`, `factuur_pdf.mjs`, `geld.mjs` |
| `bank-en-amex.md` | `amex/` | `bank.mjs` |
| `inkoop.md` (inkoopfacturen uit de mail) | `inkoop/` | |
| `bedrijf.md` (het bedrijfsoverzicht) | `bedrijf/` | |

### H. Mail en communicatie

| Document | Mappen | Losse bestanden |
|---|---|---|
| `mail.md` (DZT Mail: mailboxen, weging, concepten, versturen, regels) | `mail/`, `mailclient/` | `gmail.mjs`, `mailweergave.js`, `handtekening.mjs` |
| `chat-en-teambord.md` | `chat/`, `teambord/` | |
| `gedeeld-uit-whatsapp.md` | `deel/` | |

### I. Command, Kantoor en assistent

| Document | Mappen | Losse bestanden |
|---|---|---|
| `command.md` (het Command-scherm van de eigenaar) | | `index.html`, `app.js`, `jedag.js`, `sw.js`, `werklijst-toets.mjs` |
| `kantoor.md` (het Kantoor: de motor, het dossier, feedback, tips) | `kantoor/` | |
| `vandaag-en-dag.md` (Open, Vandaag, de dag, bundels en meldingen, de agenda) | `vandaag/`, `dag/`, `meldingen/` | `agenda.mjs`, `voorbereiding.mjs`, `klaargezet.mjs` |
| `assistent-en-gesprek.md` (de briefing, het scherm-kanaal, de gesprekstools, Vraag DZT) | `assistent/`, `scherm/`, `vraagdzt/` | `mcp.mjs`, `mcp-http.mjs`, `mcp-tools.mjs` |
| `notities.md` | | `notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notion-notities.mjs`, `toets-notitiefoto.mjs`, `foto_verklein.py` |
| `regels-en-ketens.md` (DZT Regels, ketens en stappen) | `regels/`, `ketens/` | |
| `werknemers-en-locatie.md` (het bord van de AI-werknemers, aanwezigheid) | `werknemers/`, `locatie/` | |
| `notion-archief.md` | `notion-archief/` | |

### J. Team en leren

| Document | Mappen | Losse bestanden |
|---|---|---|
| `learning.md` (DZT Learning, de kennisbank, de gedeelde leermotor) | `learning/`, `leren/` | `learning.html`, `learning.js` |
| `hr-en-offboarding.md` (alleen wat het scherm kan en wie erbij mag) | `hr/`, `offboarding/` | |

### K. Marketing

| Document | Mappen | Losse bestanden |
|---|---|---|
| `marketing-en-content.md` | `marketing/`, `content/` | |

### L. Alleen de eigenaar (privé)

Van deze onderdelen alleen wat het scherm kan en wie erbij mag, niet de inhoud ([sjabloon](sjabloon-module.md), regel 6).

| Document | Mappen | Losse bestanden |
|---|---|---|
| `prive.md` (Groei, Fit, Verbouwing, Financiën, Strategie) | `groei/`, `fit/`, `verbouwing/`, `financien/`, `strategie/` | |

## Twijfel bij de toewijzing

Gevonden door Claude op 20 december 2026, bij het maken van deze indeling:

- `klaargezet.mjs`, `adresteller.mjs`, `foto_verklein.py` en `werklijst-toets.mjs`: toegewezen op de naam, niet gelezen `[onbekend]`.
- `huisstijl/` maakt documenten in de DZT-stijl voor een groep MCP-tools; het staat nu bij de schil en hoort mogelijk bij
  `uren-mcp.md` of bij een eigen document.
- `inkooporder/` staat bij Sales (`orders-en-po.md`); het is inkoop door het team en kan ook bij Geld horen.
- `kantoor/` is met 31 bestanden en ruim 10.000 regels groot en bevat ook de dashboardkeuze, feedback en offertehulp. Het document
  wordt mogelijk gesplitst.
- `mail/` is met 47 bestanden en ruim 14.000 regels de grootste map. Het document wordt mogelijk gesplitst.
- `app.js` (10.624 regels) is het Command-scherm en bevat schermen van bijna elk domein. Elk moduledocument beschrijft zijn eigen
  deel van `app.js`; `command.md` beschrijft het geheel en wat overblijft.
- `server.mjs` (2411 regels) start bijna alle achtergrondtaken. Elk moduledocument beschrijft zijn eigen taken;
  `platform-server.md` beschrijft de server zelf.

## Controle

Vanuit de hoofdmap van dzt-personal. Geen uitvoer betekent: alles is toegewezen.

```bash
P=~/Projects/dzt-portal; I=development/dzt-portal-v2/docs/indeling.md
git -C $P ls-files | awk -F/ 'NF>1{print $1"/"} NF==1{print $1}' | sort -u | while read n; do grep -qF "\`$n\`" $I || echo "niet toegewezen: $n"; done
```
