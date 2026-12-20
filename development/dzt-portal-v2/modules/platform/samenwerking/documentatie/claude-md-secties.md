# Samenwerking: de secties van `CLAUDE.md`

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

`CLAUDE.md` telt 4012 regels. De titel staat op regel 1 (`# DZT Uren — werkregels`) met een inleiding tot regel 5. Daarna volgen 140 secties met een kop op niveau twee. Er is één kop op niveau drie (regel 2835).

**Hoe gemaakt:** de koppen en hun regelnummers zijn uit het bestand gelezen `[gecontroleerd]`. De kolom Waarover is een omschrijving van de kop, zonder namen van klanten of personen en zonder de inhoud van Strategie, HR en Privé. De kolom Hoort bij is ingedeeld op de kop, de eerste regel van de sectie en de bestandsnamen die daarin staan, tegen `aanpak/indeling.md`; de secties zelf zijn niet helemaal gelezen, behalve de regels 1-193. Waar de indeling niet uit de kop volgt, staat `[onbekend]`.

| Regels | Waarover | Hoort bij (module) |
|---|---|---|
| 6-33 | Vaste ontwikkelafspraken uit het bouwplan: één module tegelijk, rechten op de server, eenheden, SQL-waarden als parameter, `npm audit` in de keten, keuring van Neryx-waarnemingen, de regel Strategie eerst lezen (inhoud van Strategie niet overgenomen), strijdigheid met de harde grenzen | samenwerking; raakt toetsen-en-poorten, server, project-documenten |
| 34-49 | Besluiten van de eigenaar van 12 oktober 2026: Harvest uitfaseren, de overstap op 1 januari 2027, geen Exact-koppeling, accounts, offertenummers | samenwerking; raakt harvest-en-overstap, facturen, offertes |
| 50-57 | De vier fasen van de bouw | samenwerking |
| 58-116 | Opbouw: server en poort, database en rollen, migraties, eenheden, namen van geheimen, de commando's, toetsen en uitrollen, de uitrolmomenten, de release note bij elke uitrol (regels 90-98), de keten, de bouwpoort, terugrollen, sleutels, back-up | server; uitrol-en-bewaking; toetsen-en-poorten; datamodel; geheimen-en-koppelingen; samenwerking (release note) |
| 117-132 | Samenwerking met Codex: de rolverdeling, `AGENTS.md` bindend, het productieslot, de worktree en de trailer van Codex | samenwerking; raakt uitrol-en-bewaking |
| 133-155 | Wie is wie: hoe de server de aanvrager herkent en welke accounts en rollen er zijn (persoonsgegevens niet overgenomen) | identiteit |
| 156-170 | Vaste regels: vergrendelde uren, archiveren in plaats van wissen, de CSV, CSRF, één transactie per mutatie met `Idempotency-Key` en audit, Harvest alleen lezen, het seintje van de locatie zonder bon | server; raakt uren, harvest-en-overstap, werknemers-en-locatie |
| 171-193 | De Windows-taak van de dienst, back-ups, de lichte factuurdump, de GitHub-push, ruwe fouten, de MCP in `mcp.mjs` | uitrol-en-bewaking; raakt facturen, assistent-en-gesprek |
| 194-220 | Uren: de weekroute, importeren, tarieven | uren |
| 221-279 | Offertes opstellen en de productdatabase | offertes |
| 280-326 | Facturen (route C) | facturen |
| 327-334 | De agenda per medewerker | uren; vandaag-en-dag (`agenda.mjs`) |
| 335-356 | Sales en offertes (fase 2) | offertes; kansen |
| 357-417 | Offertes importeren uit een PDF | offertes |
| 418-445 | DZT Mail | mail-kern; mail-weging-en-concepten |
| 446-452 | Nog open: de tunnel, Access en wat nog moest gebeuren | identiteit; uitrol-en-bewaking |
| 453-524 | Ritten | ritten-en-reiskosten |
| 525-537 | Declaraties en de toegang per persoon | declaraties; identiteit |
| 538-552 | Notities | notities |
| 553-576 | Stemnotities | verslag-en-opnames |
| 577-594 | Offline (PWA) in Command | command; uren |
| 595-605 | Naam, adres en app | server |
| 606-614 | Meldingen aan de eigenaar (vervangen door de bundels) | vandaag-en-dag |
| 615-634 | Fit (privé; inhoud niet overgenomen) | prive |
| 635-646 | Verbouwing (privé; inhoud niet overgenomen) | prive |
| 647-665 | Groei (privé; inhoud niet overgenomen) | prive |
| 666-688 | Financiën (privé; inhoud niet overgenomen) | prive |
| 689-713 | Geld: de bankimport | bank-en-amex; facturen |
| 714-727 | Care-contracten | care |
| 728-737 | Ritten en bonnen: correctie na goedkeuring en doorbelasten | ritten-en-reiskosten; declaraties |
| 738-752 | Opvolgen in Sales | kansen |
| 753-764 | De triagezeef op Linear | service |
| 765-805 | Het Kantoor: niets gebeurt zonder het Ja van de eigenaar | kantoor-motor |
| 806-824 | Sales en marketing: outbound | kantoor-motor; kansen |
| 825-847 | Eén schrijver per veld (tussen het portaal, Notion en het oude Command Center) | geheimen-en-koppelingen; raakt notion-archief |
| 848-863 | Een leveranciersofferte die binnenkomt wordt een conceptofferte | kantoor-hulp |
| 864-874 | Voorlezen met een eigen stem | kantoor-motor |
| 875-884 | Het Vandaag-dashboard | vandaag-en-dag |
| 885-932 | Vandaag als assistent | vandaag-en-dag |
| 933-970 | Open (revamp fase 1) | vandaag-en-dag |
| 971-996 | Wie het doet (`vandaag/wie.mjs`) | vandaag-en-dag |
| 997-1008 | Je dag | vandaag-en-dag; profiel-en-team |
| 1009-1039 | Klantprofielen | klanten |
| 1040-1069 | Achtergrondtaken en opruimen (`elke` in `achtergrond.mjs`) | achtergrond-en-ai |
| 1070-1100 | Het privacyfilter (in de schaduw) | achtergrond-en-ai |
| 1101-1129 | Thuis, kantoor of weg (locatie fase 0) | werknemers-en-locatie |
| 1130-1137 | Facturen naar Exact (gebouwd op 20 oktober 2026, verwijderd op 25 oktober 2026) | facturen |
| 1138-1153 | Dag: weer, verkeer en klantbriefing | vandaag-en-dag |
| 1154-1185 | Dag: reis (privé) | vandaag-en-dag |
| 1186-1205 | Dag: de denktank | vandaag-en-dag |
| 1206-1256 | Moment en de opening van de assistent | vandaag-en-dag |
| 1257-1292 | Bundels, het weekbericht en het planblok per dagsoort | vandaag-en-dag; mail-naar-werk |
| 1293-1323 | Context per mailvoorstel | mail-weging-en-concepten |
| 1324-1391 | Dagplan, voorbereidingscheck en weer thuis | vandaag-en-dag |
| 1392-1421 | Vertrekmelding en Navigeer | vandaag-en-dag |
| 1422-1435 | Het werkblok met zijn zaak | vandaag-en-dag |
| 1436-1457 | Rol, toon en context van de assistent | kantoor-motor |
| 1458-1494 | De meetingkaart en notities | vandaag-en-dag; notities |
| 1495-1532 | Onderweg naar een klant: alleen wat telt, de klant, het kaartje en de live rit (klantnaam in de kop niet overgenomen) | vandaag-en-dag |
| 1533-1544 | In de training: de trainingskaart | vandaag-en-dag |
| 1545-1576 | De lijst uit de mail en de vaste balk | vandaag-en-dag |
| 1577-1592 | De autostand onderweg en de huisstijlkleuren | vandaag-en-dag; command |
| 1593-1602 | De stijl door de hele app | command |
| 1603-1634 | Afronden ter plaatse, Eerder vandaag en de terugweg | vandaag-en-dag |
| 1635-1651 | Naar huis: rijtijd en file | vandaag-en-dag |
| 1652-1671 | De koppeling met een navigatie-app en per minuut verversen | vandaag-en-dag |
| 1672-1704 | Uren slimmer: + Uren met voorstellen en de assistent | uren |
| 1705-1718 | Het scherm en de DZT-koppeling | assistent-en-gesprek |
| 1719-1804 | DZT Sales op een eigen host (fase 1) | kansen |
| 1805-1838 | Sales in DZT: de kansen in de database | kansen |
| 1839-1867 | Offboarding (HR; inhoud niet overgenomen) | hr-en-offboarding |
| 1868-1901 | DZT Regels | regels-en-ketens |
| 1902-1921 | De kennisbank in PostgreSQL | learning |
| 1922-1936 | Troubleshoot bij een ticket | service |
| 1937-1966 | Vraag DZT: eerst regel, dan de eigen index, dan AI | assistent-en-gesprek |
| 1967-1984 | Ketens en stappen in PostgreSQL | regels-en-ketens |
| 1985-2009 | Klanten, contacten, projecten en contracten in PostgreSQL | klanten |
| 2010-2024 | Kleine to-do's in PostgreSQL | mail-naar-werk; zoeken-en-inbox |
| 2025-2045 | Het hele Notion-archief in PostgreSQL | notion-archief |
| 2046-2059 | Hulp: de ? in elke app | schil `[onbekend]`: de kop noemt geen map |
| 2060-2078 | Klantrapporten | klanten |
| 2079-2095 | Uren-app: vertrekpunt en klantkeuze | uren |
| 2096-2154 | Uren-app: Instellingen en de reisrij | uren |
| 2155-2170 | Uren per taak | uren |
| 2171-2215 | Uren-app offline | uren |
| 2216-2254 | Werk offline: de wachtrij hersteld | werk-scherm |
| 2255-2403 | Het portaal offline, fase 2 | schil; home |
| 2404-2426 | DZT Werk: projecten P3, de koppelingen | projecten |
| 2427-2449 | DZT Werk: projectsoort en Vul aan met AI | projecten |
| 2450-2476 | DZT Werk: bijlagen uit Linear | service |
| 2477-2515 | DZT Werk: pakket B voor Service | service |
| 2516-2574 | DZT Werk: pakket A voor Service, de supportmailbox | service |
| 2575-2605 | Conceptvoorstellen | mail-weging-en-concepten |
| 2606-2622 | Feedback van het team | kantoor-hulp |
| 2623-2636 | Acquisitie in DZT Sales | kansen |
| 2637-2741 | De team-MCP (regel 2719: de groep portaal met `wat_is_nieuw`) | uren-mcp |
| 2742-2756 | Profiel en Team in het portaal | profiel-en-team |
| 2757-2781 | Marketing | marketing-en-content |
| 2782-2851 | DZT Werk: Service zonder Linear, het teamoverleg en de overdracht; met de enige subkop op regel 2835 (het ticket in het kort en Leg uit met AI) | service; projecten |
| 2852-2944 | Mijn DZT: het klantportaal | klantportaal |
| 2945-2995 | De offerte als webpagina in Mijn DZT | klantportaal |
| 2996-3019 | Uren naar payroll | payroll |
| 3020-3061 | Declaraties: akkoord tot een grensbedrag en de bundel naar de boekhouding (namen in de kop niet overgenomen) | declaraties |
| 3062-3074 | De projectpagina opgeruimd | projecten; werk-scherm |
| 3075-3097 | De team-MCP uitgebreid: limieten, documenten en het projectlog | uren-mcp |
| 3098-3114 | Het inboxpaneel op de telefoon | zoeken-en-inbox |
| 3115-3132 | Het maatje is weg, agenda koppelen op Instellingen | uren |
| 3133-3178 | Het Care-rapport per kwartaal | care |
| 3179-3198 | Care-contract bij akkoord en Care bovenaan | care |
| 3199-3248 | De oplevering per project | project-uitvoering |
| 3249-3263 | Sales › Bedrijf: het bedrijfsoverzicht | bedrijf |
| 3264-3288 | Onderweg en Binnen met foto | project-uitvoering |
| 3289-3340 | Reiskosten bij een buitenlandreis | ritten-en-reiskosten |
| 3341-3355 | Scope en levering per project | project-uitvoering |
| 3356-3370 | Een rapport als webpagina bewerken | projecten; verslag-en-opnames `[onbekend]`: op de kop ingedeeld |
| 3371-3406 | De wachter | uitrol-en-bewaking |
| 3407-3429 | AI-werknemers: de Claude-sessies live | werknemers-en-locatie |
| 3430-3449 | Strategie (inhoud niet overgenomen) | prive |
| 3450-3475 | Pakbonnen | project-uitvoering |
| 3476-3489 | Voortgang per project | project-uitvoering |
| 3490-3522 | DZT-style via Claude: de groep stijl | uren-mcp; schil |
| 3523-3534 | Dashboard per onderdeel | home |
| 3535-3558 | Het teambord, fase 1 | chat-en-teambord |
| 3559-3588 | Support oppakken en escalatie | service |
| 3589-3605 | Nieuwe klant? | klanten |
| 3606-3628 | De mailronde: mail wordt projecttaak | mail-naar-werk |
| 3629-3649 | Inkooporders (PO) door het team | orders-en-po |
| 3650-3669 | Het berichtencentrum en de triagemelding | zoeken-en-inbox; chat-en-teambord |
| 3670-3684 | De teamchat | chat-en-teambord |
| 3685-3697 | Chat aan de MCP: koppelbare groepen | chat-en-teambord; uren-mcp |
| 3698-3773 | De securitybot | beveiliging |
| 3774-3796 | RustDesk als toegang op afstand | beveiliging `[onbekend]`: ingedeeld op `beveiliging/match.mjs`, het enige bestand uit de repo dat bij een zoektocht in de sectie opviel; de sectie is niet gelezen |
| 3797-3824 | Licenties in het portaal en een offerte zonder PO | project-uitvoering; orders-en-po |
| 3825-3846 | Wie is waar | profiel-en-team |
| 3847-3870 | Verlof, vrije uren en overwerk | verlof |
| 3871-3887 | Command naar het portaal | command |
| 3888-3906 | Techlead en beheer zonder de eigenaar | identiteit |
| 3907-3936 | Mail met minder model: korte samenvatting en afzendergeheugen | mail-weging-en-concepten |
| 3937-3973 | De AI-route: eigen sleutel, terugval en uit | achtergrond-en-ai |
| 3974-4012 | Klant en invoer: verbeterpunten van 20 december 2026 | klanten; raakt meer modules `[onbekend]`: alleen de kop en de eerste regel gelezen |

## Wat opvalt aan de opbouw

- De secties staan in de volgorde waarin ze zijn toegevoegd, niet per module: dezelfde module komt op meer plekken terug (bijvoorbeeld uren op de regels 194, 1672, 2079, 2096, 2155, 2171 en 3115).
- Bijna elke kop draagt een datum; de meeste secties beginnen met een citaat van de eigenaar of een verwijzing naar een plan buiten de repo (`C:\Users\...\plannen\`). Die plannen staan niet in de kopie `[gecontroleerd]`: de map `plannen/` ontbreekt in de repo.
- De sectie op regel 1130 beschrijft een module die volgens de kop zelf is verwijderd.
- De publicatieroute voor Codex (`AGENTS.md:101-122`) heeft geen eigen sectie in `CLAUDE.md`; het woord Codex komt alleen voor op de regels 117-131 en 3874.
