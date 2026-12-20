# Indeling: van mappen en bestanden naar modules

> **Status:** besloten (Losseny, 20 december 2026: *"ja is goed"* op de indeling in domeinen; de splitsing van `mail/`, `kantoor/` en
> `werk/` over meer modules is daarna door Claude gemaakt op zijn regel dat megabestanden niet de bedoeling zijn).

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
| `server` | SRV | de server, de hosts, statische bestanden en de router |  | `server.mjs`, `hulp.mjs`, `db.mjs`, `package.json`, `package-lock.json`, `.nvmrc`, `.gitignore` |
| `identiteit` | IDT | inloggen, rollen, rechten en het tweede slot van de eigenaar | `eigenaarslot/` | `access.mjs`, `google-login.mjs`, `login.html`, `opslot.js` |
| `achtergrond-en-ai` | ACH | het raamwerk voor achtergrondtaken, de AI-route, het privacyfilter en push |  | `achtergrond.mjs`, `ai-route.mjs`, `privacyfilter.mjs`, `push.mjs` |
| `geheimen-en-koppelingen` | GEH | de geheimenstore, de sleutelscripts, de Notion-koppeling en Drive |  | `geheimen.mjs`, `koppeling.mjs`, `drive.mjs`, `sleutel-backup.mjs`, `sleutel-drive-amex.mjs`, `sleutel-drive-docmap.mjs`, `sleutel-drive-lezen.mjs`, `sleutel-drive.mjs`, `sleutel-harvest.mjs`, `sleutel-notion-schrijven.mjs`, `sleutel-notion.mjs`, `sleutel-openai.mjs`, `sleutel-routes.mjs` |
| `uitrol-en-bewaking` | UIT | starten, uitrollen, terugrollen, back-up, de wachter en de voordeur | `voordeur/`, `scripts/`, `.github/` | `herstart.mjs`, `uitrol.mjs`, `uitrol-toets.mjs`, `wachter.mjs`, `wachter-toets.mjs`, `setup.mjs`, `backup.mjs`, `herstelproef.mjs`, `productieslot.mjs`, `productieslot-toets.mjs` |
| `toetsen-en-poorten` | TPO | de toetsketen, de toetsdatabase, de bouwpoort en de SQL-poort |  | `toets.mjs`, `toets-keten.mjs`, `toets-slot.mjs`, `toetsdb.mjs`, `bouwpoort.mjs`, `bouwpoort.json`, `sql-poort.mjs`, `sql-poort.json` |
| `datamodel` | DAT | het mechanisme van de migraties en het datamodel als geheel, per groep tabellen | `migraties/` |  |
| `beveiliging` | BEV | de securitybot | `beveiliging/` |  |
| `samenwerking` | SAM | de werkregels voor Claude en Codex, releases en de bestaande documentatie van v1 | `codex/`, `releases/`, `docs/` | `CLAUDE.md`, `AGENTS.md` |

## Schil en Home

Map: `modules/schil-en-home/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `schil` | SCH | de gedeelde schil: menu, thema, offline-hulp, de stijl en documenten in de huisstijl | `iconen/`, `huisstijl/` | `dzt-schil.js`, `schilwerker.js`, `dzt-app.css`, `manifest.json` |
| `home` | HOM | Home in het portaal, het dashboard per sectie, Volgende en kies je dashboard | `portaal/`, `sectie/`, `volgende/`, `kies/` |  |
| `zoeken-en-inbox` | ZOE | zoeken door alle modules, de inbox en de eigen todo's | `zoek/`, `inbox/`, `eigentodo/` |  |
| `profiel-en-team` | PRF | profiel, Team, Je dag, Wie is waar, het kantoorscherm en punten en seizoen | `profiel/`, `team/`, `wieiswaar/`, `kantoorscherm/`, `seizoen/` |  |

## Uren en reizen

Map: `modules/uren-en-reizen/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `uren` | URN | uren schrijven, weken, indienen en goedkeuren, de Uren-app | `urenapp/` | `uren.mjs`, `urenimport.mjs`, `toets-uren-reis-agenda.mjs` |
| `uren-mcp` | MCP | de team-MCP: de koppeling van Claude voor het team, met zijn groepen tools | `urenmcp/` |  |
| `ritten-en-reiskosten` | RIT | ritten, het vertrekadres, de routeberekening en reiskosten | `ritten/` | `ritten.mjs`, `ritnalopen.mjs`, `vertrekadres.mjs`, `reiskosten.mjs`, `reiskosten-toets.mjs`, `adresteller.mjs` |
| `declaraties` | DEC | declaraties en bonnen | `declaraties/` | `declaraties.mjs` |
| `verlof` | VRL | verlof, vrije uren en overwerk | `verlof/` |  |
| `payroll` | PAY | uren naar payroll | `payroll/` |  |
| `harvest-en-overstap` | HAR | de import uit Harvest en de overstap |  | `harvest.mjs`, `overstap.mjs` |

## Werk (Service, Projecten, Dev)

Map: `modules/werk/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `service` | SVC | tickets en support: Mijn werk, storingen, escalatie, troubleshoot, taaktemplates en de triage | `klus/`, `triage/`, `werk/ (deel)` |  |
| `projecten` | PRJ | projecten, projecttaken, uitvoering uit de agenda, projectlog, projectnotities en overleg | `werk/ (deel)` |  |
| `werk-scherm` | WSC | de pagina van Werk als geheel: opbouw, navigatie, offline en de servicewerker | `werk/ (deel)` |  |
| `project-documenten` | PDO | documenten per project, projectdocumentatie, de documentatiemap in Drive en Neryx-documentatie | `documenten/`, `docmap/`, `neryx/`, `werk/ (deel)` |  |
| `project-uitvoering` | PUI | voortgang, scope en levering, oplevering, pakbonnen, Onderweg en Binnen en licenties | `voortgang/`, `scope/`, `oplevering/`, `pakbon/`, `ontvangst/`, `licentie/` |  |
| `verslag-en-opnames` | VSL | van meeting naar verslag, de Wispr-lezer, stemnotities en de idee-recorder | `verslag/`, `wispr/`, `stemnotitie/`, `idee/` |  |

## Klanten

Map: `modules/klanten/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `klanten` | KLA | klantprofielen, de klantkaart, klantdocumenten en een nieuwe klant | `klanten/` |  |
| `care` | CAR | Care en het Care-rapport | `care/` | `care.mjs` |
| `klantportaal` | KPO | Mijn DZT: het klantportaal, de klantlogin en de offerte als webpagina | `klantportaal/`, `webofferte/` |  |
| `rinkel` | RNK | wie belt er | `rinkel/` |  |

## Sales

Map: `modules/sales/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `kansen` | KNS | Deals, kansen, Vandaag in Sales, opvolgen, acquisitie en aanvragen van de website | `salesapp/`, `salesdb/`, `opvolgen/`, `acquisitie/`, `webaanvraag/` |  |
| `offertes` | OFF | offertes maken, importeren, de PDF, producten, termijnen en voorwaarden | `sales/`, `offertekit/`, `voorwaarden/` | `sales.mjs`, `offerte-hoofdstuk.mjs`, `offerte-lang.mjs`, `offerte-regels.mjs`, `offerte-uit-mail.mjs`, `offerte_lees.py`, `offerte_pdf.py`, `offertestatus.js`, `offertestatus-toets.mjs`, `producten.mjs`, `producten-notion.mjs`, `termijnen.mjs`, `termijnen-toets.mjs`, `rekenaar.js`, `rekenaar-toets.mjs`, `voorstel-toets.mjs`, `toets-offerte-uit-mail.mjs`, `toets-offerteimport.mjs` |
| `orders-en-po` | ORD | het orderoverzicht, PO binnen en inkooporders | `orders/`, `po/`, `inkooporder/` |  |

## Geld

Map: `modules/geld/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `facturen` | FAC | facturen, de factuur-PDF en geld als eenheid |  | `facturen.mjs`, `factuur_pdf.mjs`, `geld.mjs` |
| `bank-en-amex` | BNK | de bankimport en AMEX per periode | `amex/` | `bank.mjs` |
| `inkoop` | INK | inkoopfacturen uit de mail | `inkoop/` |  |
| `bedrijf` | BDR | het bedrijfsoverzicht | `bedrijf/` |  |

## Mail en communicatie

Map: `modules/mail-en-communicatie/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `mail-kern` | MLK | DZT Mail: mailboxen, gesprekken, de werklijst, de koppeling met Gmail, regels en het losse mailvenster | `mailclient/`, `mail/ (deel)` | `gmail.mjs`, `mailweergave.js` |
| `mail-weging-en-concepten` | MLW | de weging van mail, acties, concepten, versturen en verwijderen op klik, wachten en samenvatten | `mail/ (deel)` | `handtekening.mjs` |
| `mail-naar-werk` | MLN | van mail naar werk: de mailronde, koppelregels, projectlog en bijlagen, het planblok en todo's | `mail/ (deel)` |  |
| `chat-en-teambord` | CHT | de chat voor het team en het teambord | `chat/`, `teambord/` |  |
| `gedeeld-uit-whatsapp` | DEL | gedeeld uit WhatsApp | `deel/` |  |

## Command, Kantoor en assistent

Map: `modules/command-kantoor-en-assistent/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `command` | CMD | het Command-scherm van de eigenaar als geheel |  | `index.html`, `app.js`, `jedag.js`, `sw.js`, `werklijst-toets.mjs` |
| `kantoor-motor` | KTM | het Kantoor: de motor, de bronnen, de routes, tips, leads en de vraag aan het Kantoor | `kantoor/ (deel)` |  |
| `kantoor-hulp` | KTH | het dossier, feedback, kies je dashboard, offerte binnen en de prijsaanvraag | `kantoor/ (deel)` |  |
| `vandaag-en-dag` | VND | Open, Vandaag, de dag, bundels en meldingen en de agenda | `vandaag/`, `dag/`, `meldingen/` | `agenda.mjs`, `voorbereiding.mjs`, `klaargezet.mjs` |
| `assistent-en-gesprek` | ASS | de briefing, het scherm-kanaal, de gesprekstools voor Claude en Vraag DZT | `assistent/`, `scherm/`, `vraagdzt/` | `mcp.mjs`, `mcp-http.mjs`, `mcp-tools.mjs` |
| `notities` | NOT | notities, de notitie met AI, het dossier uit notities en notities uit Notion |  | `notities.mjs`, `notitie-ai.mjs`, `notitie-dossier.mjs`, `notion-notities.mjs`, `toets-notitiefoto.mjs`, `foto_verklein.py` |
| `regels-en-ketens` | RGL | DZT Regels en ketens en stappen | `regels/`, `ketens/` |  |
| `werknemers-en-locatie` | WNL | het bord van de AI-werknemers en aanwezigheid | `werknemers/`, `locatie/` |  |
| `notion-archief` | NAR | het Notion-archief in de database | `notion-archief/` |  |

## Team en leren

Map: `modules/team-en-leren/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `learning` | LRN | DZT Learning, de kennisbank en de gedeelde leermotor | `learning/`, `leren/` | `learning.html`, `learning.js` |
| `hr-en-offboarding` | HRO | HR en offboarding | `hr/`, `offboarding/` |  |

## Marketing

Map: `modules/marketing/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `marketing-en-content` | MKT | de contentagenda en de Content Hub | `marketing/`, `content/` |  |

## Alleen de eigenaar (privé)

Map: `modules/prive/`

| Module | Code | Wat | Mappen van de repo | Losse bestanden |
|---|---|---|---|---|
| `prive` | PRV | Groei, Fit, Verbouwing, Financiën en Strategie | `groei/`, `fit/`, `verbouwing/`, `financien/`, `strategie/` |  |

## Verdeelde mappen

Drie mappen van de repo zijn te groot voor één module en zijn per bestand verdeeld.

### `werk/`

| Module | Bestanden |
|---|---|
| `service` | `OVERSTAP.md`, `aanvulling.mjs`, `dubbel.mjs`, `escalatie-schakelaar.mjs`, `escalatie.mjs`, `foto.mjs`, `kern.mjs`, `lezers.mjs`, `partner.mjs`, `push.mjs`, `routes.mjs`, `signalen.mjs`, `spiegel.mjs`, `stagepool.mjs`, `storing.mjs`, `support.mjs`, `terugkerend.mjs`, `toets-a.mjs`, `toets-b.mjs`, `toets-dev.mjs`, `toets-escalatie.mjs`, `toets-geencontract.mjs`, `toets-klantoverzicht.mjs`, `toets-lezers.mjs`, `toets-partner.mjs`, `toets-service.mjs`, `toets-stagepool.mjs`, `toets-storing.mjs`, `toets-template.mjs`, `toets-troubleshoot.mjs`, `toets.mjs`, `troubleshoot.mjs`, `uitleg.mjs`, `werk.webmanifest` |
| `projecten` | `projecten.mjs`, `projecttaken.mjs`, `projectauto.mjs`, `projectlog.mjs`, `projectnotitie.mjs`, `overleg.mjs`, `meetingrapport.mjs`, `engineering.mjs`, `toets-nieuwproject.mjs`, `toets-projectauto.mjs` |
| `werk-scherm` | `scherm.js`, `offline.js`, `sw.js`, `werk.html`, `toets-offline.mjs` |
| `project-documenten` | `projectdoc.mjs`, `projectdoc-import.mjs`, `projectdoc-rapport.mjs`, `toets-projectdoc.mjs` |

### `mail/`

| Module | Bestanden |
|---|---|
| `mail-kern` | `bakken.mjs`, `cc-dagzin.js`, `cc-datum.js`, `domain.mjs`, `filter.mjs`, `gmail-dienst.mjs`, `gmail/client.mjs`, `gmail/crypto.mjs`, `gmail/index.mjs`, `gmail/normalize.mjs`, `gmail/toets-prullenbak.mjs`, `mail-board.mjs`, `mail-visibility.mjs`, `regels.mjs`, `regeltabel.mjs`, `routes.mjs`, `toets.mjs`, `verzonden.mjs`, `weergave-toets.mjs`, `werk.mjs`, `werklijst.mjs` |
| `mail-weging-en-concepten` | `weging.mjs`, `acties.mjs`, `concepten.mjs`, `concepten-ai.mjs`, `concept-opdracht.mjs`, `stapel.mjs`, `verstuur.mjs`, `verwijder.mjs`, `naar-gmail.mjs`, `wachten.mjs`, `samenvatting.mjs`, `stil.mjs`, `adrescheck.mjs`, `toets-adrescheck.mjs` |
| `mail-naar-werk` | `mailronde.mjs`, `koppelregel.mjs`, `koppelregel-toets.mjs`, `projectbijlage.mjs`, `projectlog-regel.mjs`, `projectvoorstel.mjs`, `planblok.mjs`, `notion-todo.mjs`, `todo-db.mjs`, `toets-todo-db.mjs`, `toets-mailronde.mjs`, `offertewijziging.mjs` |

### `kantoor/`

| Module | Bestanden |
|---|---|
| `kantoor-motor` | `bronnen.mjs`, `dzt-voor-het-team.md`, `kern.mjs`, `leads.mjs`, `leveranciers.mjs`, `linear.mjs`, `motor.mjs`, `routes.mjs`, `stem.mjs`, `tips.mjs`, `toets-stem.mjs`, `toets-tips.mjs`, `toets-vraag.mjs`, `toets-werkwoord.mjs`, `toets.mjs`, `vraag.mjs`, `werkwoord.mjs`, `zoekhook.mjs`, `zoekvraag.mjs` |
| `kantoor-hulp` | `dossier.mjs`, `feedback.mjs`, `feedback-claude.mjs`, `feedback-werk.mjs`, `dashboardkeuze.mjs`, `offerte-binnen.mjs`, `prijsaanvraag.mjs`, `toets-dossier.mjs`, `toets-feedback.mjs`, `toets-dashboardkeuze.mjs`, `toets-offerte.mjs`, `toets-prijsaanvraag.mjs` |

## Aandachtspunten per module

- `server`: `server.mjs` start bijna alle achtergrondtaken en bevat routes van andere modules; beschrijf hier de server zelf en wat bij geen andere module hoort.
- `identiteit`: De sloten per host en per rol staan in `server.mjs`.
- `geheimen-en-koppelingen`: Alleen de naam van de plek van een geheim, nooit een waarde.
- `toetsen-en-poorten`: `toets.mjs` is de hoofdtoets van veel modules; beschrijf hier de opzet, niet elke toets.
- `datamodel`: 469 migraties: lees het mechanisme en een steekproef en bouw de groepen op uit inventaris/tabellen. Een functionaliteit is hier een groep tabellen met zijn regels (sloten, triggers, rechten op de database).
- `samenwerking`: Van `docs/` en `CLAUDE.md` een overzicht: welk document of welke sectie waarover gaat en bij welke module het hoort. De inhoud van Strategie niet overnemen.
- `uren`: De proefmodule; al geschreven.
- `service`: Het scherm staat in `werk/scherm.js`; beschrijf daaruit het deel van Service en het Dev-bord.
- `projecten`: Het scherm staat in `werk/scherm.js`; beschrijf daaruit het deel van Projecten.
- `werk-scherm`: De functionaliteiten van Service en Projecten horen bij die modules; beschrijf hier het raamwerk van het scherm en wat overblijft.
- `mail-kern`: `mail/toets.mjs` is de gedeelde toets van de drie mailmodules.
- `command`: `app.js` bevat schermen van bijna elk domein; die horen bij hun module. Beschrijf hier de opbouw, de navigatie, offline en per scherm in één regel bij welke module het hoort.
- `hr-en-offboarding`: Alleen wat het scherm kan en wie erbij mag; geen inhoud en geen namen.
- `prive`: Alleen wat het scherm kan en wie erbij mag; niets van de inhoud (leerstof, doelen, bedragen, besluiten).

## Gedeelde bestanden

- `server.mjs` bevat routes en achtergrondtaken van bijna elke module. Elke module beschrijft zijn eigen routes en taken daaruit;
  `platform/server` beschrijft de server zelf.
- `app.js` (het Command-scherm) en `werk/scherm.js` bevatten schermen van meer modules. Elke module beschrijft zijn eigen deel;
  `command` en `werk-scherm` beschrijven het geheel.
- `toets.mjs` en `mail/toets.mjs` zijn gedeelde toetsen.
