# Modules van v1

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Een map per domein, daarin een map per module. De opbouw van een module staat in [../aanpak/sjabloon-module.md](../aanpak/sjabloon-module.md), de toewijzing van de repo in [../aanpak/indeling.md](../aanpak/indeling.md). Deze lijst is gemaakt met `scripts/indeling.py`.

| Domein | Module | Code | Wat | Stand | Functionaliteiten |
|---|---|---|---|---|---|
| [Platform](platform/platform.md) | [server](platform/server/server.md) | SRV | de server, de hosts, statische bestanden en de router | geschreven | 47 |
| [Platform](platform/platform.md) | [identiteit](platform/identiteit/identiteit.md) | IDT | inloggen, rollen, rechten en het tweede slot van de eigenaar | geschreven | 40 |
| [Platform](platform/platform.md) | [achtergrond-en-ai](platform/achtergrond-en-ai/achtergrond-en-ai.md) | ACH | het raamwerk voor achtergrondtaken, de AI-route, het privacyfilter en push | geschreven | 33 |
| [Platform](platform/platform.md) | [geheimen-en-koppelingen](platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md) | GEH | de geheimenstore, de sleutelscripts, de Notion-koppeling en Drive | geschreven | 28 |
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
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | declaraties | DEC | declaraties en bonnen | niet gestart |  |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | verlof | VRL | verlof, vrije uren en overwerk | niet gestart |  |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | payroll | PAY | uren naar payroll | niet gestart |  |
| [Uren en reizen](uren-en-reizen/uren-en-reizen.md) | harvest-en-overstap | HAR | de import uit Harvest en de overstap | niet gestart |  |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | service | SVC | tickets en support: Mijn werk, storingen, escalatie, troubleshoot, taaktemplates en de triage | niet gestart |  |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | projecten | PRJ | projecten, projecttaken, uitvoering uit de agenda, projectlog, projectnotities en overleg | niet gestart |  |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | werk-scherm | WSC | de pagina van Werk als geheel: opbouw, navigatie, offline en de servicewerker | niet gestart |  |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | project-documenten | PDO | documenten per project, projectdocumentatie, de documentatiemap in Drive en Neryx-documentatie | niet gestart |  |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | project-uitvoering | PUI | voortgang, scope en levering, oplevering, pakbonnen, Onderweg en Binnen en licenties | niet gestart |  |
| [Werk (Service, Projecten, Dev)](werk/werk.md) | verslag-en-opnames | VSL | van meeting naar verslag, de Wispr-lezer, stemnotities en de idee-recorder | niet gestart |  |
| [Klanten](klanten/klanten.md) | klanten | KLA | klantprofielen, de klantkaart, klantdocumenten en een nieuwe klant | niet gestart |  |
| [Klanten](klanten/klanten.md) | care | CAR | Care en het Care-rapport | niet gestart |  |
| [Klanten](klanten/klanten.md) | klantportaal | KPO | Mijn DZT: het klantportaal, de klantlogin en de offerte als webpagina | niet gestart |  |
| [Klanten](klanten/klanten.md) | rinkel | RNK | wie belt er | niet gestart |  |
| [Sales](sales/sales.md) | kansen | KNS | Deals, kansen, Vandaag in Sales, opvolgen, acquisitie en aanvragen van de website | niet gestart |  |
| [Sales](sales/sales.md) | offertes | OFF | offertes maken, importeren, de PDF, producten, termijnen en voorwaarden | niet gestart |  |
| [Sales](sales/sales.md) | orders-en-po | ORD | het orderoverzicht, PO binnen en inkooporders | niet gestart |  |
| [Geld](geld/geld.md) | facturen | FAC | facturen, de factuur-PDF en geld als eenheid | niet gestart |  |
| [Geld](geld/geld.md) | bank-en-amex | BNK | de bankimport en AMEX per periode | niet gestart |  |
| [Geld](geld/geld.md) | inkoop | INK | inkoopfacturen uit de mail | niet gestart |  |
| [Geld](geld/geld.md) | bedrijf | BDR | het bedrijfsoverzicht | niet gestart |  |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | mail-kern | MLK | DZT Mail: mailboxen, gesprekken, de werklijst, de koppeling met Gmail, regels en het losse mailvenster | niet gestart |  |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | mail-weging-en-concepten | MLW | de weging van mail, acties, concepten, versturen en verwijderen op klik, wachten en samenvatten | niet gestart |  |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | mail-naar-werk | MLN | van mail naar werk: de mailronde, koppelregels, projectlog en bijlagen, het planblok en todo's | niet gestart |  |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | chat-en-teambord | CHT | de chat voor het team en het teambord | niet gestart |  |
| [Mail en communicatie](mail-en-communicatie/mail-en-communicatie.md) | gedeeld-uit-whatsapp | DEL | gedeeld uit WhatsApp | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | command | CMD | het Command-scherm van de eigenaar als geheel | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | kantoor-motor | KTM | het Kantoor: de motor, de bronnen, de routes, tips, leads en de vraag aan het Kantoor | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | kantoor-hulp | KTH | het dossier, feedback, kies je dashboard, offerte binnen en de prijsaanvraag | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | vandaag-en-dag | VND | Open, Vandaag, de dag, bundels en meldingen en de agenda | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | assistent-en-gesprek | ASS | de briefing, het scherm-kanaal, de gesprekstools voor Claude en Vraag DZT | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | notities | NOT | notities, de notitie met AI, het dossier uit notities en notities uit Notion | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | regels-en-ketens | RGL | DZT Regels en ketens en stappen | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | werknemers-en-locatie | WNL | het bord van de AI-werknemers en aanwezigheid | niet gestart |  |
| [Command, Kantoor en assistent](command-kantoor-en-assistent/command-kantoor-en-assistent.md) | notion-archief | NAR | het Notion-archief in de database | niet gestart |  |
| [Team en leren](team-en-leren/team-en-leren.md) | learning | LRN | DZT Learning, de kennisbank en de gedeelde leermotor | niet gestart |  |
| [Team en leren](team-en-leren/team-en-leren.md) | hr-en-offboarding | HRO | HR en offboarding | niet gestart |  |
| [Marketing](marketing/marketing.md) | marketing-en-content | MKT | de contentagenda en de Content Hub | niet gestart |  |
| [Alleen de eigenaar (privé)](prive/prive.md) | prive | PRV | Groei, Fit, Verbouwing, Financiën en Strategie | niet gestart |  |

Functionaliteiten in geschreven modules: 627.
