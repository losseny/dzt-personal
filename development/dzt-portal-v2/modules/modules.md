# Modules van v1

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Een map per domein, daarin een map per module. De opbouw van een module staat in [../aanpak/sjabloon-module.md](../aanpak/sjabloon-module.md), de toewijzing van de repo in [../aanpak/indeling.md](../aanpak/indeling.md). Deze lijst is gemaakt met `scripts/indeling.py`.

| Domein | Module | Code | Wat | Stand | Functionaliteiten |
|---|---|---|---|---|---|
| [Platform](platform/platform.md) | [server](platform/server/server.md) | SRV | de server, de hosts, statische bestanden en de router | geschreven | 47 |
| [Platform](platform/platform.md) | [identiteit](platform/identiteit/identiteit.md) | IDT | inloggen, rollen, rechten en het tweede slot van de eigenaar | geschreven | 40 |
| [Platform](platform/platform.md) | [achtergrond-en-ai](platform/achtergrond-en-ai/achtergrond-en-ai.md) | ACH | het raamwerk voor achtergrondtaken, de AI-route, het privacyfilter en push | geschreven | 33 |
| [Platform](platform/platform.md) | [geheimen-en-koppelingen](platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md) | GEH | de geheimenstore, de sleutelscripts, de Notion-koppeling en Drive | geschreven | 29 |
| [Platform](platform/platform.md) | [uitrol-en-bewaking](platform/uitrol-en-bewaking/uitrol-en-bewaking.md) | UIT | starten, uitrollen, terugrollen, back-up, de wachter en de voordeur | geschreven | 38 |
| [Platform](platform/platform.md) | [toetsen-en-poorten](platform/toetsen-en-poorten/toetsen-en-poorten.md) | TPO | de toetsketen, de toetsdatabase, de bouwpoort en de SQL-poort | geschreven | 23 |
| [Platform](platform/platform.md) | [datamodel](platform/datamodel/datamodel.md) | DAT | het mechanisme van de migraties en het datamodel als geheel, per groep tabellen | geschreven | 45 |
| [Platform](platform/platform.md) | [beveiliging](platform/beveiliging/beveiliging.md) | BEV | de securitybot | geschreven | 19 |
| [Platform](platform/platform.md) | [samenwerking](platform/samenwerking/samenwerking.md) | SAM | de werkregels voor Claude en Codex, releases en de bestaande documentatie van v1 | geschreven | 21 |
| [Schil en Home](schil-en-home/schil-en-home.md) | [schil](schil-en-home/schil/schil.md) | SCH | de gedeelde schil: menu, thema, offline-hulp, de stijl en documenten in de huisstijl | geschreven | 51 |
| [Schil en Home](schil-en-home/schil-en-home.md) | [home](schil-en-home/home/home.md) | HOM | Home in het portaal, het dashboard per sectie, Volgende en kies je dashboard | geschreven | 71 |
| [Schil en Home](schil-en-home/schil-en-home.md) | [zoeken-en-inbox](schil-en-home/zoeken-en-inbox/zoeken-en-inbox.md) | ZOE | zoeken door alle modules, de inbox en de eigen todo's | geschreven | 36 |
| [Schil en Home](schil-en-home/schil-en-home.md) | [profiel-en-team](schil-en-home/profiel-en-team/profiel-en-team.md) | PRF | profiel, Team, Je dag, Wie is waar, het kantoorscherm en punten en seizoen | geschreven | 30 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [uren](uren-en-reizen/uren/uren.md) | URN | uren schrijven, weken, indienen en goedkeuren, de Uren-app | geschreven | 46 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [uren-mcp](uren-en-reizen/uren-mcp/uren-mcp.md) | MCP | de team-MCP: de koppeling van Claude voor het team, met zijn groepen tools | geschreven | 68 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [ritten-en-reiskosten](uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md) | RIT | ritten, het vertrekadres, de routeberekening en reiskosten | geschreven | 31 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [declaraties](uren-en-reizen/declaraties/declaraties.md) | DEC | declaraties en bonnen | geschreven | 24 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [verlof](uren-en-reizen/verlof/verlof.md) | VRL | verlof, vrije uren en overwerk | geschreven | 16 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [payroll](uren-en-reizen/payroll/payroll.md) | PAY | uren naar payroll | geschreven | 14 |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | [harvest-en-overstap](uren-en-reizen/harvest-en-overstap/harvest-en-overstap.md) | HAR | de import uit Harvest en de overstap | geschreven | 19 |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | [service](werk/service/service.md) | SVC | tickets en support: Mijn werk, storingen, escalatie, troubleshoot, taaktemplates en de triage | geschreven | 65 |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | [projecten](werk/projecten/projecten.md) | PRJ | projecten, projecttaken, uitvoering uit de agenda, projectlog, projectnotities en overleg | geschreven | 56 |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | [werk-scherm](werk/werk-scherm/werk-scherm.md) | WSC | de pagina van Werk als geheel: opbouw, navigatie, offline en de servicewerker | geschreven | 30 |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | [project-documenten](werk/project-documenten/project-documenten.md) | PDO | documenten per project, projectdocumentatie, de documentatiemap in Drive en Neryx-documentatie | geschreven | 48 |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | [project-uitvoering](werk/project-uitvoering/project-uitvoering.md) | PUI | voortgang, scope en levering, oplevering, pakbonnen, Onderweg en Binnen en licenties | geschreven | 52 |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | [verslag-en-opnames](werk/verslag-en-opnames/verslag-en-opnames.md) | VSL | van meeting naar verslag, de Wispr-lezer, stemnotities en de idee-recorder | geschreven | 26 |
| [Klanten](klanten/klanten.md) | [klanten](klanten/klanten/klanten.md) | KLA | klantprofielen, de klantkaart, klantdocumenten en een nieuwe klant | geschreven | 39 |
| [Klanten](klanten/klanten.md) | [care](klanten/care/care.md) | CAR | Care en het Care-rapport | geschreven | 33 |
| [Klanten](klanten/klanten.md) | [klantportaal](klanten/klantportaal/klantportaal.md) | KPO | Mijn DZT: het klantportaal, de klantlogin en de offerte als webpagina | geschreven | 60 |
| [Klanten](klanten/klanten.md) | [rinkel](klanten/rinkel/rinkel.md) | RNK | wie belt er | geschreven | 9 |
| [Sales](sales/sales.md) | [kansen](sales/kansen/kansen.md) | KNS | Deals, kansen, Vandaag in Sales, opvolgen, acquisitie en aanvragen van de website | geschreven | 38 |
| [Sales](sales/sales.md) | [offertes](sales/offertes/offertes.md) | OFF | offertes maken, importeren, de PDF, producten, termijnen en voorwaarden | geschreven | 40 |
| [Sales](sales/sales.md) | [orders-en-po](sales/orders-en-po/orders-en-po.md) | ORD | het orderoverzicht, PO binnen en inkooporders | geschreven | 32 |
| [Geld](geld/geld.md) | [facturen](geld/facturen/facturen.md) | FAC | facturen, de factuur-PDF en geld als eenheid | geschreven | 29 |
| [Geld](geld/geld.md) | [bank-en-amex](geld/bank-en-amex/bank-en-amex.md) | BNK | de bankimport en AMEX per periode | geschreven | 30 |
| [Geld](geld/geld.md) | [inkoop](geld/inkoop/inkoop.md) | INK | inkoopfacturen uit de mail | geschreven | 22 |
| [Geld](geld/geld.md) | [bedrijf](geld/bedrijf/bedrijf.md) | BDR | het bedrijfsoverzicht | geschreven | 11 |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | [mail-kern](mail-en-communicatie/mail-kern/mail-kern.md) | MLK | DZT Mail: mailboxen, gesprekken, de werklijst, de koppeling met Gmail, regels en het losse mailvenster | geschreven | 55 |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | [mail-weging-en-concepten](mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md) | MLW | de weging van mail, acties, concepten, versturen en verwijderen op klik, wachten en samenvatten | geschreven | 46 |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | [mail-naar-werk](mail-en-communicatie/mail-naar-werk/mail-naar-werk.md) | MLN | van mail naar werk: de mailronde, koppelregels, projectlog en bijlagen, het planblok en todo's | geschreven | 36 |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | [chat-en-teambord](mail-en-communicatie/chat-en-teambord/chat-en-teambord.md) | CHT | de chat voor het team en het teambord | geschreven | 27 |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | [gedeeld-uit-whatsapp](mail-en-communicatie/gedeeld-uit-whatsapp/gedeeld-uit-whatsapp.md) | DEL | gedeeld uit WhatsApp | geschreven | 11 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [command](command-kantoor-en-assistent/command/command.md) | CMD | het Command-scherm van de eigenaar als geheel | geschreven | 46 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [kantoor-motor](command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md) | KTM | het Kantoor: de motor, de bronnen, de routes, tips, leads en de vraag aan het Kantoor | geschreven | 49 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [kantoor-hulp](command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md) | KTH | het dossier, feedback, kies je dashboard, offerte binnen en de prijsaanvraag | geschreven | 36 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [vandaag-en-dag](command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md) | VND | Open, Vandaag, de dag, bundels en meldingen en de agenda | geschreven | 59 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [assistent-en-gesprek](command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md) | ASS | de briefing, het scherm-kanaal, de gesprekstools voor Claude en Vraag DZT | geschreven | 49 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [notities](command-kantoor-en-assistent/notities/notities.md) | NOT | notities, de notitie met AI, het dossier uit notities en notities uit Notion | geschreven | 30 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [regels-en-ketens](command-kantoor-en-assistent/regels-en-ketens/regels-en-ketens.md) | RGL | DZT Regels en ketens en stappen | geschreven | 34 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [werknemers-en-locatie](command-kantoor-en-assistent/werknemers-en-locatie/werknemers-en-locatie.md) | WNL | het bord van de AI-werknemers en aanwezigheid | geschreven | 21 |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | [notion-archief](command-kantoor-en-assistent/notion-archief/notion-archief.md) | NAR | het Notion-archief in de database | geschreven | 11 |
| [Team en leren](team-en-leren/team-en-leren.md) | [learning](team-en-leren/learning/learning.md) | LRN | DZT Learning, de kennisbank en de gedeelde leermotor | geschreven | 52 |
| [Team en leren](team-en-leren/team-en-leren.md) | [hr-en-offboarding](team-en-leren/hr-en-offboarding/hr-en-offboarding.md) | HRO | HR en offboarding | geschreven | 21 |
| [Marketing](marketing/marketing.md) | [marketing-en-content](marketing/marketing-en-content/marketing-en-content.md) | MKT | de contentagenda en de Content Hub | geschreven | 33 |
| [Alleen de eigenaar (privé)](prive/prive.md) | [prive](prive/prive/prive.md) | PRV | Groei, Fit, Verbouwing, Financiën en Strategie | geschreven | 43 |

Functionaliteiten in geschreven modules: 1980.
