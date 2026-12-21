# Indeling: van mappen en bestanden naar modules

> **Status:** besloten (Losseny, 20 december 2026: *"ja is goed"* op de indeling in domeinen; de splitsing van `mail/`, `kantoor/` en
> `werk/` over meer modules is daarna door Claude gemaakt op zijn regel dat megabestanden niet de bedoeling zijn). Gewijzigd op
> 21 december 2026 (besluit Losseny: *"verdeel scripts per bestand en voer de 11 verplaatsingen door"*): `scripts/` per bestand
> verdeeld en elf bestanden of groepen verplaatst. Opnieuw gewijzigd op 21 december 2026 (besluit Losseny: *"alles klopt"* op het
> advies van Claude): vijf twijfelgevallen verplaatst. De onderbouwing staat in `controle/indeling-nagelopen/`.

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Waarom dit bestand bestaat:** een functionaliteit loopt vaak over meer dan één map van de repo. Dit bestand verdeelt elke map en
elk bestand over precies één module, zodat niets twee keer en niets nul keer wordt beschreven.

**Hoe gemaakt:** met `scripts/indeling.py`; de toewijzing staat in dat script. De toewijzing is gedaan op de naam van de map, de kop
van het grootste bestand en het menu van het portaal (`dzt-schil.js:664`). Niet elk bestand is vooraf gelezen: wat bij het schrijven
van een module verkeerd blijkt te staan, wordt in het script verplaatst.

**Controle:** het script vergelijkt de toewijzing met alle bestanden van de repo op het meetpunt.
Uitkomst: 1286 bestanden, 55 modules in 12 domeinen, alles precies één keer toegewezen.

## Platform

Map: `modules/platform/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `server` | SRV | de server, de hosts, statische bestanden en de router |  | `server.mjs`, `hulp.mjs`, `db.mjs`, `adresteller.mjs`, `package.json`, `package-lock.json`, `.nvmrc`, `.gitignore` |
| `identiteit` | IDT | inloggen, rollen, rechten en het tweede slot van de eigenaar | `eigenaarslot/`, `scripts/ (deel)` | `access.mjs`, `google-login.mjs`, `login.html`, `opslot.js` |
| `achtergrond-en-ai` | ACH | het raamwerk voor achtergrondtaken, de AI-route, het privacyfilter en push |  | `achtergrond.mjs`, `ai-route.mjs`, `privacyfilter.mjs`, `push.mjs` |
| `geheimen-en-koppelingen` | GEH | de geheimenstore, de sleutelscripts, de Notion-koppeling en Drive | `scripts/ (deel)` | `geheimen.mjs`, `koppeling.mjs`, `drive.mjs`, `sleutel-backup.mjs`, `sleutel-drive-amex.mjs`, `sleutel-drive-docmap.mjs`, `sleutel-drive-lezen.mjs`, `sleutel-drive.mjs`, `sleutel-harvest.mjs`, `sleutel-notion-schrijven.mjs`, `sleutel-notion.mjs`, `sleutel-openai.mjs`, `sleutel-routes.mjs` |
| `uitrol-en-bewaking` | UIT | starten, uitrollen, terugrollen, back-up, de wachter en de voordeur | `voordeur/`, `.github/`, `scripts/ (deel)` | `herstart.mjs`, `uitrol.mjs`, `uitrol-toets.mjs`, `wachter.mjs`, `wachter-toets.mjs`, `setup.mjs`, `backup.mjs`, `herstelproef.mjs`, `productieslot.mjs`, `productieslot-toets.mjs` |
| `toetsen-en-poorten` | TPO | de toetsketen, de toetsdatabase, de bouwpoort en de SQL-poort |  | `toets.mjs`, `toets-keten.mjs`, `toets-slot.mjs`, `toetsdb.mjs`, `bouwpoort.mjs`, `bouwpoort.json`, `sql-poort.mjs`, `sql-poort.json` |
| `datamodel` | DAT | het mechanisme van de migraties en het datamodel als geheel, per groep tabellen | `migraties/` |  |
| `beveiliging` | BEV | de securitybot | `beveiliging/` |  |
| `samenwerking` | SAM | de werkregels voor Claude en Codex, releases en de bestaande documentatie van v1 | `codex/`, `releases/`, `docs/`, `scripts/ (deel)` | `CLAUDE.md`, `AGENTS.md` |

## Schil en Home

Map: `modules/schil-en-home/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `schil` | SCH | de gedeelde schil: menu, thema, offline-hulp, de stijl en documenten in de huisstijl | `iconen/`, `huisstijl/` | `dzt-schil.js`, `schilwerker.js`, `dzt-app.css` |
| `home` | HOM | Home in het portaal, het dashboard per sectie, Volgende en kies je dashboard | `portaal/`, `sectie/`, `volgende/`, `kies/`, `kantoor/ (deel)` |  |
| `zoeken-en-inbox` | ZOE | zoeken door alle modules, de inbox en de eigen todo's | `zoek/`, `inbox/`, `eigentodo/` |  |
| `profiel-en-team` | PRF | profiel, Team, Je dag, Wie is waar, het kantoorscherm en punten en seizoen | `profiel/`, `team/`, `wieiswaar/`, `kantoorscherm/`, `seizoen/` |  |

## Uren en reizen

Map: `modules/uren-en-reizen/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `uren` | URN | uren schrijven, weken, indienen en goedkeuren, de Uren-app | `urenapp/`, `scripts/ (deel)` | `uren.mjs`, `urenimport.mjs`, `toets-uren-reis-agenda.mjs` |
| `uren-mcp` | MCP | de team-MCP: de koppeling van Claude voor het team, met zijn groepen tools | `urenmcp/` |  |
| `ritten-en-reiskosten` | RIT | ritten, het vertrekadres, de routeberekening en reiskosten | `ritten/` | `ritten.mjs`, `ritnalopen.mjs`, `vertrekadres.mjs`, `reiskosten.mjs`, `reiskosten-toets.mjs` |
| `declaraties` | DEC | declaraties en bonnen | `declaraties/` | `declaraties.mjs` |
| `verlof` | VRL | verlof, vrije uren en overwerk | `verlof/` |  |
| `payroll` | PAY | uren naar payroll | `payroll/` |  |
| `harvest-en-overstap` | HAR | de import uit Harvest en de overstap | `scripts/ (deel)` | `harvest.mjs`, `overstap.mjs` |

## Werk (Service, Projecten, Dev)

Map: `modules/werk/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `service` | SVC | tickets en support: Mijn werk, storingen, escalatie, troubleshoot, taaktemplates en de triage | `klus/`, `triage/`, `werk/ (deel)`, `scripts/ (deel)` |  |
| `projecten` | PRJ | projecten, projecttaken, uitvoering uit de agenda, projectlog, projectnotities en overleg | `werk/ (deel)` |  |
| `werk-scherm` | WSC | de pagina van Werk als geheel: opbouw, navigatie, offline en de servicewerker | `werk/ (deel)` |  |
| `project-documenten` | PDO | documenten per project, projectdocumentatie, de documentatiemap in Drive en Neryx-documentatie | `documenten/`, `docmap/`, `neryx/`, `werk/ (deel)`, `scripts/ (deel)` |  |
| `project-uitvoering` | PUI | voortgang, scope en levering, oplevering, pakbonnen, Onderweg en Binnen en licenties | `voortgang/`, `scope/`, `oplevering/`, `pakbon/`, `ontvangst/`, `licentie/`, `scripts/ (deel)` |  |
| `verslag-en-opnames` | VSL | van meeting naar verslag, de Wispr-lezer, stemnotities en de idee-recorder | `verslag/`, `wispr/`, `stemnotitie/`, `idee/`, `scripts/ (deel)` |  |

## Klanten

Map: `modules/klanten/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `klanten` | KLA | klantprofielen, de klantkaart, klantdocumenten en een nieuwe klant | `klanten/ (deel)` |  |
| `care` | CAR | Care en het Care-rapport | `care/` | `care.mjs` |
| `klantportaal` | KPO | Mijn DZT: het klantportaal, de klantlogin en de offerte als webpagina | `klantportaal/`, `webofferte/`, `scripts/ (deel)` |  |
| `rinkel` | RNK | wie belt er | `rinkel/`, `scripts/ (deel)` |  |

## Sales

Map: `modules/sales/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `kansen` | KNS | Deals, kansen, Vandaag in Sales, opvolgen, acquisitie en aanvragen van de website | `salesapp/`, `salesdb/`, `opvolgen/`, `acquisitie/`, `webaanvraag/`, `scripts/ (deel)` |  |
| `offertes` | OFF | offertes maken, importeren, de PDF, producten, termijnen en voorwaarden | `sales/`, `offertekit/`, `voorwaarden/`, `scripts/ (deel)` | `sales.mjs`, `offerte-hoofdstuk.mjs`, `offerte-lang.mjs`, `offerte-regels.mjs`, `offerte-uit-mail.mjs`, `offerte_lees.py`, `offerte_pdf.py`, `offertestatus.js`, `offertestatus-toets.mjs`, `producten.mjs`, `producten-notion.mjs`, `termijnen.mjs`, `termijnen-toets.mjs`, `rekenaar.js`, `rekenaar-toets.mjs`, `toets-offerte-uit-mail.mjs`, `toets-offerteimport.mjs`, `foto_verklein.py` |
| `orders-en-po` | ORD | het orderoverzicht, PO binnen en inkooporders | `orders/`, `po/`, `inkooporder/`, `klanten/ (deel)` |  |

## Geld

Map: `modules/geld/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `facturen` | FAC | facturen, de factuur-PDF en geld als eenheid | `scripts/ (deel)` | `facturen.mjs`, `factuur_pdf.mjs`, `geld.mjs` |
| `bank-en-amex` | BNK | de bankimport en AMEX per periode | `amex/` | `bank.mjs` |
| `inkoop` | INK | inkoopfacturen uit de mail | `inkoop/`, `scripts/ (deel)` |  |
| `bedrijf` | BDR | het bedrijfsoverzicht | `bedrijf/` |  |

## Mail en communicatie

Map: `modules/mail-en-communicatie/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `mail-kern` | MLK | DZT Mail: mailboxen, gesprekken, de werklijst, de koppeling met Gmail, regels en het losse mailvenster | `mailclient/`, `mail/ (deel)`, `scripts/ (deel)` | `gmail.mjs`, `mailweergave.js`, `werklijst-toets.mjs` |
| `mail-weging-en-concepten` | MLW | de weging van mail, acties, concepten, versturen en verwijderen op klik, wachten en samenvatten | `mail/ (deel)`, `scripts/ (deel)` | `handtekening.mjs`, `voorstel-toets.mjs` |
| `mail-naar-werk` | MLN | van mail naar werk: de mailronde, koppelregels, projectlog en bijlagen, het planblok en todo's | `mail/ (deel)`, `scripts/ (deel)` |  |
| `chat-en-teambord` | CHT | de chat voor het team en het teambord | `chat/`, `teambord/` |  |
| `gedeeld-uit-whatsapp` | DEL | gedeeld uit WhatsApp | `deel/`, `scripts/ (deel)` |  |

## Command, Kantoor en assistent

Map: `modules/command-kantoor-en-assistent/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `command` | CMD | het Command-scherm van de eigenaar als geheel |  | `index.html`, `app.js`, `sw.js`, `manifest.json` |
| `kantoor-motor` | KTM | het Kantoor: de motor, de bronnen, de routes, tips, leads en de vraag aan het Kantoor | `kantoor/ (deel)`, `scripts/ (deel)` |  |
| `kantoor-hulp` | KTH | het dossier, feedback, kies je dashboard, offerte binnen en de prijsaanvraag | `kantoor/ (deel)` |  |
| `vandaag-en-dag` | VND | Open, Vandaag, de dag, bundels en meldingen en de agenda | `vandaag/`, `dag/`, `meldingen/`, `scripts/ (deel)` | `agenda.mjs`, `voorbereiding.mjs`, `klaargezet.mjs`, `jedag.js` |
| `assistent-en-gesprek` | ASS | de briefing, het scherm-kanaal, de gesprekstools voor Claude en Vraag DZT | `assistent/`, `scherm/`, `vraagdzt/`, `kantoor/ (deel)`, `scripts/ (deel)` | `mcp.mjs`, `mcp-http.mjs`, `mcp-tools.mjs` |
| `notities` | NOT | notities, de notitie met AI, het dossier uit notities en notities uit Notion |  | `notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notion-notities.mjs`, `toets-notitiefoto.mjs` |
| `regels-en-ketens` | RGL | DZT Regels en ketens en stappen | `regels/`, `ketens/`, `scripts/ (deel)` |  |
| `werknemers-en-locatie` | WNL | het bord van de AI-werknemers en aanwezigheid | `werknemers/`, `locatie/`, `scripts/ (deel)` |  |
| `notion-archief` | NAR | het Notion-archief in de database | `notion-archief/` |  |

## Team en leren

Map: `modules/team-en-leren/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `learning` | LRN | DZT Learning, de kennisbank en de gedeelde leermotor | `learning/`, `leren/`, `scripts/ (deel)` | `learning.html`, `learning.js` |
| `hr-en-offboarding` | HRO | HR en offboarding | `hr/`, `offboarding/`, `scripts/ (deel)` |  |

## Marketing

Map: `modules/marketing/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `marketing-en-content` | MKT | de contentagenda en de Content Hub | `marketing/`, `content/`, `scripts/ (deel)` |  |

## Alleen de eigenaar (privé)

Map: `modules/prive/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `prive` | PRV | Groei, Fit, Verbouwing, Financiën en Strategie | `groei/`, `fit/`, `verbouwing/`, `financien/`, `strategie/`, `scripts/ (deel)` |  |

## Verdeelde mappen

Deze mappen van de repo zijn per bestand over modules verdeeld: `werk/`, `mail/` en `kantoor/` omdat ze te groot zijn voor één module, `scripts/` omdat bijna elk script de beheeropdracht van één module is (besluit Losseny, 21 december 2026) en `klanten/` om één bestand.

### `kantoor/`

| Module | Bestanden |
|---|---|
| `home` | `dashboardkeuze.mjs`, `toets-dashboardkeuze.mjs` |
| `kantoor-motor` | `bronnen.mjs`, `kern.mjs`, `leads.mjs`, `leveranciers.mjs`, `linear.mjs`, `motor.mjs`, `routes.mjs`, `stem.mjs`, `tips.mjs`, `toets-stem.mjs`, `toets-tips.mjs`, `toets-vraag.mjs`, `toets-werkwoord.mjs`, `toets.mjs`, `werkwoord.mjs`, `zoekhook.mjs`, `zoekvraag.mjs` |
| `kantoor-hulp` | `dossier.mjs`, `feedback.mjs`, `feedback-claude.mjs`, `feedback-werk.mjs`, `offerte-binnen.mjs`, `prijsaanvraag.mjs`, `toets-dossier.mjs`, `toets-feedback.mjs`, `toets-offerte.mjs`, `toets-prijsaanvraag.mjs` |
| `assistent-en-gesprek` | `vraag.mjs`, `dzt-voor-het-team.md` |

### `klanten/`

| Module | Bestanden |
|---|---|
| `klanten` | `crm-db.mjs`, `crm-schrijf.mjs`, `documenten.mjs`, `feiten.mjs`, `kern.mjs`, `logo.mjs`, `nieuw-schakelaar.mjs`, `nieuw.mjs`, `reis.mjs`, `routes.mjs`, `team.mjs`, `toets-crm.mjs`, `toets-documenten.mjs`, `toets-nieuw.mjs`, `toets.mjs` |
| `orders-en-po` | `inkoop.mjs` |

### `mail/`

| Module | Bestanden |
|---|---|
| `mail-kern` | `bakken.mjs`, `cc-datum.js`, `domain.mjs`, `filter.mjs`, `gmail-dienst.mjs`, `gmail/client.mjs`, `gmail/crypto.mjs`, `gmail/index.mjs`, `gmail/normalize.mjs`, `gmail/toets-prullenbak.mjs`, `mail-board.mjs`, `mail-visibility.mjs`, `regels.mjs`, `regeltabel.mjs`, `routes.mjs`, `toets.mjs`, `verzonden.mjs`, `weergave-toets.mjs`, `werk.mjs`, `werklijst.mjs` |
| `mail-weging-en-concepten` | `weging.mjs`, `acties.mjs`, `concepten.mjs`, `concepten-ai.mjs`, `concept-opdracht.mjs`, `stapel.mjs`, `verstuur.mjs`, `verwijder.mjs`, `naar-gmail.mjs`, `wachten.mjs`, `samenvatting.mjs`, `stil.mjs`, `adrescheck.mjs`, `toets-adrescheck.mjs`, `cc-dagzin.js`, `offertewijziging.mjs` |
| `mail-naar-werk` | `mailronde.mjs`, `koppelregel.mjs`, `koppelregel-toets.mjs`, `projectbijlage.mjs`, `projectlog-regel.mjs`, `projectvoorstel.mjs`, `planblok.mjs`, `notion-todo.mjs`, `todo-db.mjs`, `toets-todo-db.mjs`, `toets-mailronde.mjs` |

### `scripts/`

| Module | Bestanden |
|---|---|
| `identiteit` | `eigenaar-slot.mjs` |
| `geheimen-en-koppelingen` | `sleutel-mcp.mjs` |
| `uitrol-en-bewaking` | `ai-meting.mjs`, `opruimen.mjs`, `proef.mjs`, `taak-uren.ps1` |
| `samenwerking` | `codex.mjs` |
| `uren` | `uren.mjs` |
| `harvest-en-overstap` | `harvest-afkoppelen.mjs` |
| `service` | `werk.mjs`, `intake-droogloop.mjs`, `triage.mjs` |
| `project-documenten` | `neryx-box.mjs` |
| `project-uitvoering` | `licentie-import.mjs`, `oplevering.mjs` |
| `verslag-en-opnames` | `idee.mjs`, `stemnotitie.mjs` |
| `klantportaal` | `klantmail.mjs` |
| `rinkel` | `rinkel.mjs` |
| `kansen` | `opvolgen.mjs`, `sales-import.mjs`, `salesapp.mjs`, `webaanvraag.mjs` |
| `offertes` | `offerte-versie-samenvoegen.mjs` |
| `facturen` | `harvest-betaald.mjs` |
| `inkoop` | `inkoop.mjs` |
| `mail-kern` | `mail.mjs`, `mail-tekstherstel.mjs` |
| `mail-weging-en-concepten` | `concept-meting.mjs` |
| `mail-naar-werk` | `droogloop-offertewijziging.mjs` |
| `gedeeld-uit-whatsapp` | `deel.mjs` |
| `kantoor-motor` | `kantoor.mjs`, `kantoor-bericht.mjs`, `kantoor-leads.mjs` |
| `vandaag-en-dag` | `meldingen.mjs` |
| `assistent-en-gesprek` | `vraag.mjs` |
| `regels-en-ketens` | `ketens.mjs` |
| `werknemers-en-locatie` | `locatie.mjs`, `werknemers.mjs` |
| `learning` | `learning.mjs` |
| `hr-en-offboarding` | `hr-plusmin.mjs`, `hr-vul.mjs` |
| `marketing-en-content` | `marketing.mjs` |
| `prive` | `fit.mjs`, `groei.mjs`, `verbouwing.mjs`, `strategie.mjs` |

### `werk/`

| Module | Bestanden |
|---|---|
| `service` | `OVERSTAP.md`, `aanvulling.mjs`, `escalatie-schakelaar.mjs`, `escalatie.mjs`, `foto.mjs`, `kern.mjs`, `lezers.mjs`, `overleg.mjs`, `push.mjs`, `routes.mjs`, `signalen.mjs`, `spiegel.mjs`, `stagepool.mjs`, `storing.mjs`, `support.mjs`, `terugkerend.mjs`, `toets-a.mjs`, `toets-b.mjs`, `toets-dev.mjs`, `toets-escalatie.mjs`, `toets-geencontract.mjs`, `toets-lezers.mjs`, `toets-service.mjs`, `toets-stagepool.mjs`, `toets-storing.mjs`, `toets-template.mjs`, `toets-troubleshoot.mjs`, `toets.mjs`, `troubleshoot.mjs`, `uitleg.mjs` |
| `projecten` | `projecten.mjs`, `projecttaken.mjs`, `projectauto.mjs`, `projectlog.mjs`, `projectnotitie.mjs`, `meetingrapport.mjs`, `toets-nieuwproject.mjs`, `toets-projectauto.mjs`, `dubbel.mjs`, `partner.mjs`, `toets-partner.mjs`, `toets-klantoverzicht.mjs` |
| `werk-scherm` | `scherm.js`, `offline.js`, `sw.js`, `werk.html`, `toets-offline.mjs`, `werk.webmanifest` |
| `project-documenten` | `projectdoc.mjs`, `projectdoc-import.mjs`, `projectdoc-rapport.mjs`, `toets-projectdoc.mjs`, `engineering.mjs` |

## Gedeelde bestanden

- `server.mjs` bevat routes en achtergrondtaken van bijna elke module. Elke module beschrijft zijn eigen routes en taken daaruit;
  `platform/server` beschrijft de server zelf.
- `app.js` (het Command-scherm) en `werk/scherm.js` bevatten schermen van meer modules. Elke module beschrijft zijn eigen deel;
  `command` en `werk-scherm` beschrijven het geheel.
- `toets.mjs` en `mail/toets.mjs` zijn gedeelde toetsen.

Twaalf bestanden staan bij één module maar worden door veel modules gebruikt. Ze blijven staan waar ze staan; elke andere module
noemt ze als koppeling (besluit Losseny, 21 december 2026: *"alles klopt"* op het advies van Claude). Het gebruik komt uit
`scripts/gebruik.py`; de onderbouwing staat in [../controle/indeling-nagelopen/gedeelde-hulp.md](../controle/indeling-nagelopen/gedeelde-hulp.md).

| Bestand of functie | Staat bij | Gebruikt door |
|---|---|---|
| `geld.mjs` | `facturen` | facturen (2), prive (2), offertes (2), declaraties, harvest-en-overstap, payroll, vandaag-en-dag |
| `factuur_pdf.mjs` (de PDF-motor) | `facturen` | project-uitvoering (3), projecten (3), klantportaal (2), learning (2), verslag-en-opnames (2) en meer |
| `gmail.mjs` | `mail-kern` | facturen, project-uitvoering, mail-weging-en-concepten, offertes, uitrol-en-bewaking, server, service (elk 1) |
| `kantoor/leveranciers.mjs` | `kantoor-motor` | orders-en-po (3), kantoor-hulp (2), schil, klanten, mail-kern, project-uitvoering, offertes, server |
| `kantoor/linear.mjs` | `kantoor-motor` | service (2), vandaag-en-dag (2), kantoor-motor, mail-naar-werk, projecten |
| `klantportaal/smtp.mjs` | `klantportaal` | uitrol-en-bewaking (2), server, service; geen bestand van klantportaal buiten de toets |
| `klantportaal/webauthn.mjs` | `klantportaal` | identiteit (1), klantportaal (1) |
| `mail/planblok.mjs` (feestdag, `VRIJ`, `SPORT`, `WERKDAG`) | `mail-naar-werk` | vandaag-en-dag (3), hr-en-offboarding (2), mail-kern (2), bank-en-amex, beveiliging, profiel-en-team, werknemers-en-locatie en meer |
| `mail/stil.mjs` (`werkdagenTussen`) | `mail-weging-en-concepten` | hr-en-offboarding (2), klanten, mail-kern, orders-en-po, server |
| `mail/weging.mjs` (`vraagClaudeCli`, de AI-aanroep) | `mail-weging-en-concepten` | vandaag-en-dag (4), mail-weging-en-concepten (4), mail-naar-werk (3), prive (2) en meer |
| `learning/stof.mjs` (`inLearning`) | `learning` | learning (4), kantoor-hulp (2), hr-en-offboarding, kantoor-motor, samenwerking, uitrol-en-bewaking, server |
| `po/pdftekst.py` | `orders-en-po` | inkoop, project-uitvoering, orders-en-po (elk 1) |

Wat een schrijver per module moet weten, staat in [aandachtspunten-per-module.md](aandachtspunten-per-module.md).
