# Indeling nagelopen: delen van gedeelde bestanden

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

**Soort C, 57 meldingen.** Een scherm, een route of een functie van module X staat in een bestand dat in de indeling bij module Y hoort. Het gaat vooral om `app.js`, `portaal/portaal.js`, `werk/scherm.js`, `sales/schermen.js`, `sales/sales.js`, `dzt-schil.js`, `server.mjs`, `mcp.mjs`, `mcp-tools.mjs` en `urenapp/urenapp.js`.

**Oordeel:** geen wijziging van de indeling. De indeling wijst hele bestanden toe en kan een deel van een bestand niet toewijzen. In bijna elke melding staat dat het deel al is beschreven bij de module waar het inhoudelijk hoort (met de code van de functionaliteit erbij) en dat de andere module het als koppeling noemt. Dat is de werkwijze uit het sjabloon (regel 10).

**Voorstel (Claude, 21 december 2026), nog niet besloten:** in `aanpak/indeling.md` per gedeeld bestand een tabel opnemen van regels naar module, opgebouwd uit deze meldingen, zodat het vervolgonderzoek per bestand weet welk deel bij welke module is beschreven.

**Niet nagelopen:** de regelnummers in deze meldingen zijn niet door Claude in de code gecontroleerd.

## De meldingen, letterlijk

### Gemeld door `achtergrond-en-ai`

- ruimOp in achtergrond.mjs:270-276 wist tabellen van identiteit (sessie, inlog_fout), de opdrachtbonnen en de webaanvragen; het bestand hoort hier, de functie is inhoudelijk van die modules (beschreven als ACH-14)
- pushRonde in push.mjs:117-166 is de vraag-push van de mail en leest bijna alleen mailtabellen; inhoudelijk hoort hij bij de modules van mail (beschreven als ACH-32)

### Gemeld door `assistent-en-gesprek`

- mcp.mjs (deel): uren_projecten, uren_lezen, uren_overzicht en uren_schrijven zijn ingangen naar uren; offerte_opstellen, offerte_producten en offerte_importeren naar offertes; rapport_opslaan naar klanten; notities_zoeken en notitie_schrijven naar notities. Hier alleen als tool beschreven (ASS-18 tot ASS-22).
- mcp-tools.mjs (deel): registreerGroei, registreerFinancien en registreerStrategie horen inhoudelijk bij prive, registreerHr bij hr-en-offboarding en registreerChat bij chat-en-teambord. Hier alleen beschreven wat de tools kunnen en wie erbij mag (ASS-39).

### Gemeld door `bank-en-amex`

- ritten.mjs regels 95-141 en 384-434 (POST /api/amexinvoer, POST /api/amexkoppel, leesAmex, koppelAmex): staat bij ritten-en-reiskosten, maar het inlezen van AMEX is het begin van AMEX per periode en hoort bij bank-en-amex
- sales/schermen.js regels 989-1249 (toonGeld, toonAnalyse, toonAmex, amexMaandKaart, indelenKaart, teDoenKaart, perCategorieKaart): sales/ staat bij offertes, maar deze schermen horen bij bank-en-amex
- bank.mjs OPEN_CENT (regels 126-129): staat in bank.mjs maar is de regel voor het open bedrag van een factuur en wordt vooral door facturen, orders en klantportaal gebruikt; past bij facturen

### Gemeld door `bedrijf`

- sales/sales.js:88-101 (toonBedrijf) en sales/sales.css:168-172: volgens indeling.md module offertes (sales/), maar het is het enige scherm van bedrijf. Hier beschreven als BDR-10 en in koppelingen.md genoemd.

### Gemeld door `chat-en-teambord`

- portaal/portaal.js, de functie team (regels 1372-1465): het teamborddeel is als CHT-26 en CHT-25 hier beschreven, maar het scherm Team zelf hoort bij home of profiel-en-team. Het staat in koppelingen.md.
- werk/scherm.js, regels 4455-4770: het scherm Chat en scherm delen staan in het bestand van Werk. Inhoudelijk horen ze bij deze module en zijn ze hier beschreven als CHT-13, CHT-14 en CHT-17.
- dzt-schil.js, regels 684, 719-729 en 985-1005: het menu-item Chat, de teller en het chat-icoon horen bij deze module (CHT-18), terwijl het bestand een gedeelde schil is.

### Gemeld door `command`

- app.js: de inhoud van bijna alle schermen hoort bij andere modules. Per scherm staat de module in de tabel in command.md. toonOpen en toonVandaag horen bij vandaag-en-dag, toonScherm en praatBlok bij assistent-en-gesprek

### Gemeld door `facturen`

- sales/schermen.js:1251-1562, 1893-2037 en 2065-2177 (de schermen Facturen, Factuur, vrije factuur, annuleren, credit, klantgegevens, versturen en de mailvensters) staan bij Offertes maar horen bij facturen
- inkoop/exact.mjs verkoopRonde (rond regel 170-230) met de tabel factuur_exact staat bij Inkoop maar verstuurt verkoopfacturen uit het portaal naar Exact: hoort bij facturen
- app.js:2569-2586 (bedrijfSectie, Bedrijfsgegevens voor de factuur onder Instellingen) is het enige scherm van GET/PUT /api/instellingen en hoort bij facturen

### Gemeld door `gedeeld-uit-whatsapp`

- werk/scherm.js:923-995 en 4970-4983 (scherm #gedeeld, kaartje, Android-deelmenu) en werk/offline.js:34 (soort gedeeld): staan in de bestanden van werk-scherm maar horen inhoudelijk bij gedeeld-uit-whatsapp; hier beschreven, in werk-scherm alleen als koppeling nodig

### Gemeld door `home`

- portaal/portaal.js (deels): bevat naast Home de schermen Profiel, Team en Wie is waar (profiel-en-team), Feedback (kantoor-hulp), Concepten (mail-weging-en-concepten, kantoor-motor), Notities en Voorbereiden (notities), HR (hr-en-offboarding), Strategie (prive), Care-klant maken (care), AI-werknemers (werknemers-en-locatie), toegang klantportaal (klantportaal), Offertes en Kansen lezen (offertes, kansen); hier beschreven als HOM-37 tot en met HOM-58 omdat de schermcode in dit bestand staat
- portaal/toets.mjs (deels): toetst vooral het slot van het portaaladres in server.mjs (server/identiteit) en de lichte stand, dztOffline en de datumkiezer uit dzt-schil.js (schil)
- volgende/toets.mjs (deels): de tweede helft toetst de kleurregel uit dzt-schil.js (schil)
- dzt-schil.js:1019-1047 (de knop Volgende) staat in een bestand van schil maar hoort functioneel bij home/volgende; beschreven als HOM-68

### Gemeld door `hr-en-offboarding`

- portaal/portaal.js:2517-2755 (hrScherm, hrMap, hrCijfers): het bestand hoort bij home, maar dit deel is het HR-scherm; beschreven in hr-en-offboarding, in koppelingen.md bij home genoemd.
- mcp-tools.mjs:641-708 (hr_lezen, hr_schrijven, heeftPersoonsnummer): ingedeeld bij assistent-en-gesprek, maar inhoudelijk HR; beschreven als HRO-11.

### Gemeld door `identiteit`

- GET /api/audit (server.mjs:744, recht audit.lezen): staat in server.mjs en is bij geen module duidelijk ondergebracht; hoort bij identiteit of bij server (als open vraag genoteerd, niet beschreven)
- De vijf routes onder /api/gebruikers, GET /api/ik, maakWie, gebruiker en alle sloten per adres en rol staan in server.mjs (module server) maar zijn hier beschreven, zoals let_op aangeeft

### Gemeld door `inkoop`

- inkoop/exact.mjs:164-227 (verkoopRonde, verkoopMail, verkoopInstelling, VERKOOP_VANAF, BETAALD_VANAF en het commando 'verkoop'): gaat over verkoopfacturen en Harvest naar het verkoopadres van Exact; hoort inhoudelijk bij facturen. Hier wel beschreven als INK-22.
- sales/schermen.js:1564-1826 (toonInkoop, inkoopVenster, betaalInstellingVenster, batchControle, ibanBlok, inkoopMeldingen): het scherm van Inkoop staat in een bestand dat volgens indeling.md bij offertes (sales/) hoort; hoort bij inkoop. Hier beschreven als het scherm van de module.

### Gemeld door `kansen`

- Het scherm Opvolgen in Command (app.js:8555-8773, toonOpvolgen) staat in een gedeeld bestand, maar hoort functioneel bij kansen/opvolgen. Het staat beschreven in KNS-26 tot en met KNS-29.

### Gemeld door `klanten`

- server.mjs:831-875 (POST /api/klanten en PUT /api/klanten/:id) staan in server.mjs maar horen bij klanten; hier beschreven als KLA-16 en KLA-17
- notities.mjs:186 (GET /api/klanten/:id/dossier) valt onder het pad /api/klanten maar hoort bij Notities; alleen genoemd in koppelingen.md

### Gemeld door `klantportaal`

- klantportaal/routes.mjs: POST /api/projectkabels/:id en leesKabels (kabellijst importeren) horen bij project-documenten (PDO); de kabels worden ook door werk/engineering.mjs beheerd
- klantportaal/routes.mjs: POST /api/zendingen en PUT /api/zending/:id (leverstatus bij een order) passen mogelijk bij orders-en-po (ORD)

### Gemeld door `mail-kern`

- mailweergave.js regels 542-597 (globalThis.conceptStapel): hoort bij mail-weging-en-concepten; de rest van het bestand bij mail-kern

### Gemeld door `mail-naar-werk`

- mail/notion-todo.mjs (deel): voerActiesUit en maakOngedaan voeren alle mailacties uit (potlood, label, teamticket, afsluiting) en horen inhoudelijk bij mail-weging-en-concepten (de acties); hier wel beschreven (MLN-25 tot en met MLN-30) omdat het bestand in de opdracht stond

### Gemeld door `mail-weging-en-concepten`

- mail/routes.mjs (de routes voor drafts, signatures, concepten, ai-draft, herinnering en waiting): toegewezen aan mail-kern maar met eigen logica van deze module (stand van Verstuur, rapportkeuring, Open concept); hier beschreven als ingang

### Gemeld door `offertes`

- sales/schermen.js:989-2037 (Geld, Analyse, Amex, Facturen, Factuur, Inkoop, Care-contracten) hoort bij facturen, bank-en-amex, inkoop en care
- sales/sales.js:88-101 (Bedrijf) hoort bij bedrijf; sales/sales.js:102-147 (Licenties) hoort bij project-uitvoering
- sales/schermen.js:2209-2238 (dossierKaart) hoort bij kantoor-hulp (routes in kantoor/dossier.mjs)
- sales/sales.js, sales.html en sales.css zijn de schil van heel Sales (Offertes, Orders, Geld, Bedrijf, Licenties), niet alleen van offertes
- Het scherm Producten in app.js:2624-2841 (module command) hoort bij offertes
- De leveranciersroutes in producten.mjs:391-459 sturen de prijsaanvraag van het Kantoor aan en horen mogelijk bij kantoor-hulp

### Gemeld door `orders-en-po`

- leesEstimates en vanEstimate in po/po.mjs worden ook gebruikt door de import van een Harvest-estimate in offertes (sales.mjs:607-612). Ze zijn hier beschreven en in koppelingen.md genoemd; de import zelf hoort bij offertes.

### Gemeld door `project-documenten`

- GET /api/projectdocrapport/:id staat in oplevering/oplevering.mjs (project-uitvoering), maar is de PDF-knop van de documentatie. De inhoud (installatieVan, rapportHtml) is hier beschreven als PDO-40, de route alleen als koppeling

### Gemeld door `project-uitvoering`

- GET /api/projectdocrapport/:id staat in oplevering/oplevering.mjs, maar is grotendeels het installatierapport van project-documenten (PDO-40); hier alleen kort als PUI-20

### Gemeld door `regels-en-ketens`

- ketens/mailsync.mjs, functie sluitTodos (en todoMagDicht, offerteTodoOpen): zet todo's in Kleine to-do's op Done of Waiting na Klaar in DZT Mail en raakt geen keten; hoort inhoudelijk bij mail-naar-werk (wel beschreven als RGL-31)

### Gemeld door `schil`

- dzt-schil.js bevat schermen waarvan de routes bij andere modules horen (feedback en check-in: kantoor-hulp; zoekvenster: zoeken-en-inbox; Vraag DZT: assistent-en-gesprek; ticketvenster: service; knop Volgende: home). Hier als scherm beschreven, de routes alleen in koppelingen.md; geen herindeling nodig, wel afstemmen met die modules
- De offline laag dztOffline in dzt-schil.js en schilwerker.js dienen alleen Home en Learning; de vlag portaal.offline en de bijbehorende pagina's en werkers horen bij home en learning. Hier beschreven als SCH-34 tot en met SCH-38

### Gemeld door `server`

- De routes voor accounts in server.mjs:751-829 (SRV-32) raken aan module identiteit en de stamdataroutes in server.mjs:831-919 (SRV-33) aan klanten en projecten; ze zijn hier beschreven omdat ze bij geen andere module in de bronnen staan (open-vragen.md punt 22)

### Gemeld door `service`

- werk/kern.mjs (deel): STANDAARD_FASES, PROJECTSOORTEN, kolomVan, blokkadesVan, tagsVan, ligtBij, urgentieSort, rapportVersie en verdeel horen bij projecten; de rest bij Service
- klus/templates.mjs (deel): projectTemplateTekst en fasesUitTemplate horen bij projecten

### Gemeld door `uitrol-en-bewaking`

- De bewaking van de GitHub-push staat in backup.mjs (regels 265-281) en de tweede luisteraar van de voordeur in server.mjs (1793-1805): hier wel beschreven (UIT-21, UIT-34), als melding dat ze buiten hun eigen bestand staan

### Gemeld door `uren-mcp`

- Het blok 'Claude (koppeling)' in app.js:2907-2922 (limieten per persoon in Beheer) is hier beschreven (MCP-07, MCP-08); het bestand app.js hoort bij de module command

### Gemeld door `vandaag-en-dag`

- agenda.mjs (deels): de Google-koppelsoorten gmail en verstuur en maakPotlood dienen DZT Mail (mail-en-communicatie); de koppelroutes zelf staan in uren.mjs (uren). Lezen en vrije momenten zijn gedeeld door veel modules

### Gemeld door `verlof`

- urenapp/urenapp.js:1512-1604 (het scherm Verlof: toonVerlof, vOverzicht, vAanvraag, vPersoon, vJaarKiezer) en urenapp/urenapp.js:1682-1683, 1714 (#verlof en het menu-item) staan in een bronbestand van Uren maar horen functioneel bij verlof; in verlof beschreven, bij Uren alleen als koppeling te noemen

### Gemeld door `werk-scherm`

- werk/scherm.js bevat ook de schermen van klanten (686-922), gedeeld-uit-whatsapp (923-996), chat-en-teambord (4455-4771), project-documenten (2297-3218), project-uitvoering en inkoop (3666-3800); die modules hebben scherm.js niet in hun bronnen, daarom hier kort beschreven als WSC-25 tot en met WSC-30. Wijs die delen bij voorkeur expliciet toe in hun let_op

### Gemeld door `werknemers-en-locatie`

- portaal/portaal.js regels 1759-1852 (werknemersScherm): het scherm van deze module staat in een bestand van home; bij deze module beschreven, bij home alleen als koppeling noemen

### Gemeld door `zoeken-en-inbox`

- inbox/inbox.js regels 360-408 (Wat is er nieuw, de release notes): het scherm staat in het bestand van de inbox, de routes in releases/ (module samenwerking); hier beschreven als ZOE-28
- portaal/portaal.js regels 970-1016 (het paneel Mijn todo's): staat in de map van module home en is het enige scherm van de eigen todo's; hier beschreven als ZOE-36
