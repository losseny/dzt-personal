# Controle: wat de schrijvers als verkeerd ingedeeld meldden

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Overzicht van de controles: [controle.md](controle.md).

Elke schrijver van een module kon melden dat een bestand uit zijn bronnen bij een andere module hoort, of andersom. Dit zijn die meldingen, letterlijk uit hun verslag. Het zijn meldingen van een schrijver (een AI-agent), geen besluiten: de indeling in `scripts/indeling.py` is alleen aangepast voor `adresteller.mjs` (naar `platform/server`, door Claude nagekeken in de code op 20 december 2026). De rest wacht op een besluit van Losseny. Nagelopen op 21 december 2026: [indeling-nagelopen/indeling-nagelopen.md](indeling-nagelopen/indeling-nagelopen.md).

Van Uren, `ritten-en-reiskosten` en de modules zonder melding staat hier niets.

## achtergrond-en-ai

- ruimOp in achtergrond.mjs:270-276 wist tabellen van identiteit (sessie, inlog_fout), de opdrachtbonnen en de webaanvragen; het bestand hoort hier, de functie is inhoudelijk van die modules (beschreven als ACH-14)
- pushRonde in push.mjs:117-166 is de vraag-push van de mail en leest bijna alleen mailtabellen; inhoudelijk hoort hij bij de modules van mail (beschreven als ACH-32)

## assistent-en-gesprek

- mcp.mjs (deel): uren_projecten, uren_lezen, uren_overzicht en uren_schrijven zijn ingangen naar uren; offerte_opstellen, offerte_producten en offerte_importeren naar offertes; rapport_opslaan naar klanten; notities_zoeken en notitie_schrijven naar notities. Hier alleen als tool beschreven (ASS-18 tot ASS-22).
- mcp-tools.mjs (deel): registreerGroei, registreerFinancien en registreerStrategie horen inhoudelijk bij prive, registreerHr bij hr-en-offboarding en registreerChat bij chat-en-teambord. Hier alleen beschreven wat de tools kunnen en wie erbij mag (ASS-39).
- voorstel-toets.mjs: toetst de koppeling als agent bij voorstellen. Het bestand hoort bij mail-weging-en-concepten en is hier alleen genoemd in toetsen.md.

## bank-en-amex

- ritten.mjs regels 95-141 en 384-434 (POST /api/amexinvoer, POST /api/amexkoppel, leesAmex, koppelAmex): staat bij ritten-en-reiskosten, maar het inlezen van AMEX is het begin van AMEX per periode en hoort bij bank-en-amex
- sales/schermen.js regels 989-1249 (toonGeld, toonAnalyse, toonAmex, amexMaandKaart, indelenKaart, teDoenKaart, perCategorieKaart): sales/ staat bij offertes, maar deze schermen horen bij bank-en-amex
- bank.mjs OPEN_CENT (regels 126-129): staat in bank.mjs maar is de regel voor het open bedrag van een factuur en wordt vooral door facturen, orders en klantportaal gebruikt; past bij facturen

## bedrijf

- sales/sales.js:88-101 (toonBedrijf) en sales/sales.css:168-172: volgens indeling.md module offertes (sales/), maar het is het enige scherm van bedrijf. Hier beschreven als BDR-10 en in koppelingen.md genoemd.

## chat-en-teambord

- portaal/portaal.js, de functie team (regels 1372-1465): het teamborddeel is als CHT-26 en CHT-25 hier beschreven, maar het scherm Team zelf hoort bij home of profiel-en-team. Het staat in koppelingen.md.
- werk/scherm.js, regels 4455-4770: het scherm Chat en scherm delen staan in het bestand van Werk. Inhoudelijk horen ze bij deze module en zijn ze hier beschreven als CHT-13, CHT-14 en CHT-17.
- dzt-schil.js, regels 684, 719-729 en 985-1005: het menu-item Chat, de teller en het chat-icoon horen bij deze module (CHT-18), terwijl het bestand een gedeelde schil is.

## command

- werklijst-toets.mjs: toetst de werklijst-logica in mailweergave.js en hoort bij mail-kern
- jedag.js: hoort mogelijk bij vandaag-en-dag. De toetsen staan in vandaag/ en Je dag (#dagbeeld) gebruikt jeDag.kortOpening en jeDag.dagPlan (app.js:3623, app.js:3684). Ik heb het hier beschreven omdat het startscherm van Command het vooral gebruikt
- app.js: de inhoud van bijna alle schermen hoort bij andere modules. Per scherm staat de module in de tabel in command.md. toonOpen en toonVandaag horen bij vandaag-en-dag, toonScherm en praatBlok bij assistent-en-gesprek

## datamodel

- Geen bestand uit migraties/ hoort elders. Andersom: het mechanisme van de migraties staat in db.mjs (ingedeeld bij server), setup.mjs en uitrol.mjs (uitrol-en-bewaking) en bouwpoort.mjs en toetsdb.mjs (toetsen-en-poorten); beschreven als DAT-01 tot en met DAT-06 op het deel over migraties en genoemd in koppelingen.md, zodat die modules het niet dubbel hoeven uit te werken

## facturen

- sales/schermen.js:1251-1562, 1893-2037 en 2065-2177 (de schermen Facturen, Factuur, vrije factuur, annuleren, credit, klantgegevens, versturen en de mailvensters) staan bij Offertes maar horen bij facturen
- inkoop/exact.mjs verkoopRonde (rond regel 170-230) met de tabel factuur_exact staat bij Inkoop maar verstuurt verkoopfacturen uit het portaal naar Exact: hoort bij facturen
- app.js:2569-2586 (bedrijfSectie, Bedrijfsgegevens voor de factuur onder Instellingen) is het enige scherm van GET/PUT /api/instellingen en hoort bij facturen
- factuur_pdf.mjs is naast de factuur-PDF de gedeelde PDF-motor (maakPdf, ASSETS, POPPINS) voor ongeveer twintig modules; mogelijk eerder een gedeeld onderdeel dan facturen
- geld.mjs wordt door tien bestanden in andere modules gebruikt (sales, harvest, financien, payroll, declaraties, vandaag); mogelijk eerder een gedeeld onderdeel dan facturen

## gedeeld-uit-whatsapp

- scripts/deel.mjs: staat volgens indeling.md bij uitrol-en-bewaking (scripts/), maar beheert alleen de toestelsleutels van deze module; hier beschreven als DEL-11
- werk/scherm.js:923-995 en 4970-4983 (scherm #gedeeld, kaartje, Android-deelmenu) en werk/offline.js:34 (soort gedeeld): staan in de bestanden van werk-scherm maar horen inhoudelijk bij gedeeld-uit-whatsapp; hier beschreven, in werk-scherm alleen als koppeling nodig

## harvest-en-overstap

- scripts/harvest-afkoppelen.mjs: staat door de map scripts/ bij uitrol-en-bewaking, maar het is de laatste import plus het afkoppelen van Harvest; hoort bij harvest-en-overstap (hier beschreven als HAR-15)
- sleutel-harvest.mjs: staat bij geheimen-en-koppelingen; het is alleen de Harvest-sleutel voor deze import en past ook bij harvest-en-overstap (hier alleen in koppelingen.md)
- scripts/harvest-betaald.mjs: staat door scripts/ bij uitrol-en-bewaking; het zet een Harvest-factuur in het portaal op betaald via facturen.mjs en hoort bij facturen

## home

- portaal/portaal.js (deels): bevat naast Home de schermen Profiel, Team en Wie is waar (profiel-en-team), Feedback (kantoor-hulp), Concepten (mail-weging-en-concepten, kantoor-motor), Notities en Voorbereiden (notities), HR (hr-en-offboarding), Strategie (prive), Care-klant maken (care), AI-werknemers (werknemers-en-locatie), toegang klantportaal (klantportaal), Offertes en Kansen lezen (offertes, kansen); hier beschreven als HOM-37 tot en met HOM-58 omdat de schermcode in dit bestand staat
- portaal/toets.mjs (deels): toetst vooral het slot van het portaaladres in server.mjs (server/identiteit) en de lichte stand, dztOffline en de datumkiezer uit dzt-schil.js (schil)
- volgende/toets.mjs (deels): de tweede helft toetst de kleurregel uit dzt-schil.js (schil)
- dzt-schil.js:1019-1047 (de knop Volgende) staat in een bestand van schil maar hoort functioneel bij home/volgende; beschreven als HOM-68
- kies/: het scherm staat bij home, de route en tabel erachter (kantoor/dashboardkeuze.mjs, dashboard_keuze, kantoor/toets-dashboardkeuze.mjs) bij kantoor-hulp
- scripts/uren.mjs:42-51 (de opdracht home voor de persoonlijke Home) staat bij uitrol-en-bewaking; hier kort beschreven als HOM-36

## hr-en-offboarding

- scripts/hr-vul.mjs en scripts/hr-plusmin.mjs: via scripts/ ingedeeld bij uitrol-en-bewaking, maar ze gaan alleen over HR; beschreven als HRO-12 in hr-en-offboarding.
- portaal/portaal.js:2517-2755 (hrScherm, hrMap, hrCijfers): het bestand hoort bij home, maar dit deel is het HR-scherm; beschreven in hr-en-offboarding, in koppelingen.md bij home genoemd.
- mcp-tools.mjs:641-708 (hr_lezen, hr_schrijven, heeftPersoonsnummer): ingedeeld bij assistent-en-gesprek, maar inhoudelijk HR; beschreven als HRO-11.

## identiteit

- GET /api/audit (server.mjs:744, recht audit.lezen): staat in server.mjs en is bij geen module duidelijk ondergebracht; hoort bij identiteit of bij server (als open vraag genoteerd, niet beschreven)
- scripts/eigenaar-slot.mjs: ingedeeld bij uitrol-en-bewaking, maar is het enige middel om de stand van het tweede slot te zetten; hier beschreven als IDT-40
- De vijf routes onder /api/gebruikers, GET /api/ik, maakWie, gebruiker en alle sloten per adres en rol staan in server.mjs (module server) maar zijn hier beschreven, zoals let_op aangeeft

## inkoop

- inkoop/exact.mjs:164-227 (verkoopRonde, verkoopMail, verkoopInstelling, VERKOOP_VANAF, BETAALD_VANAF en het commando 'verkoop'): gaat over verkoopfacturen en Harvest naar het verkoopadres van Exact; hoort inhoudelijk bij facturen. Hier wel beschreven als INK-22.
- sales/schermen.js:1564-1826 (toonInkoop, inkoopVenster, betaalInstellingVenster, batchControle, ibanBlok, inkoopMeldingen): het scherm van Inkoop staat in een bestand dat volgens indeling.md bij offertes (sales/) hoort; hoort bij inkoop. Hier beschreven als het scherm van de module.

## kansen

- scripts/salesapp.mjs, scripts/opvolgen.mjs, scripts/webaanvraag.mjs en scripts/sales-import.mjs vallen volgens indeling.md onder uitrol-en-bewaking (map scripts/), maar ze dienen alleen deze module. Ze staan hier als KNS-12, KNS-25 en KNS-38 met de opmerking '(deel)'.
- Het scherm Opvolgen in Command (app.js:8555-8773, toonOpvolgen) staat in een gedeeld bestand, maar hoort functioneel bij kansen/opvolgen. Het staat beschreven in KNS-26 tot en met KNS-29.
- migraties/1280-offerte-kans-koppelen.sql (de trigger die een offerte aan een kans koppelt) hoort bij offertes. Hier staat hij alleen in koppelingen.md.

## kantoor-hulp

- kantoor/feedback-werk.mjs: voegt samen in de productiebranch en herstart de dienst; past mogelijk beter bij samenwerking (uitrollen en releases), al hangt het aan de feedbackronde. Beschreven als KTH-33.

## kantoor-motor

- kantoor/leveranciers.mjs: hoort bij de module die Producten › Leveranciers en inkoop beheert (offertes of inkoop/orders); gebruikt door huisstijl, klanten/nieuw, mail/regeltabel, ontvangst, orders, po en producten.mjs
- kantoor/vraag.mjs en kantoor/dzt-voor-het-team.md (Vraag DZT van oktober): horen bij assistent-en-gesprek, waar vraagdzt/ hem sinds migratie 1344 vervangt
- kantoor/linear.mjs (maakIssue, doorgezet, leesService, leesToegewezen): grotendeels gebruikt door vandaag-en-dag (doorzetten, Open), werk (lezers) en mail (notion-todo); alleen toewijzen, opmerking en statusvraag zijn van het Kantoor

## klanten

- klanten/inkoop.mjs: de inkoopstatus uit Linear of werkitem; wordt ook gebruikt door orders/, ontvangst/, inkooporder/ en scherm/. Hoort volgens mij bij orders-en-po (ORD) of project-uitvoering (PUI); hier beschreven als KLA-07 omdat het op het profiel staat
- server.mjs:831-875 (POST /api/klanten en PUT /api/klanten/:id) staan in server.mjs maar horen bij klanten; hier beschreven als KLA-16 en KLA-17
- notities.mjs:186 (GET /api/klanten/:id/dossier) valt onder het pad /api/klanten maar hoort bij Notities; alleen genoemd in koppelingen.md

## klantportaal

- klantportaal/routes.mjs: POST /api/projectkabels/:id en leesKabels (kabellijst importeren) horen bij project-documenten (PDO); de kabels worden ook door werk/engineering.mjs beheerd
- klantportaal/routes.mjs: POST /api/zendingen en PUT /api/zending/:id (leverstatus bij een order) passen mogelijk bij orders-en-po (ORD)
- klantportaal/smtp.mjs: gedeelde verzendweg, ook gebruikt door werk/escalatie.mjs, wachter.mjs, inkoop, verkoop, declaraties en AMEX via klantRelay; past bij geheimen-en-koppelingen of een mailmodule
- klantportaal/webauthn.mjs en de TOTP-functies in klantportaal/login.mjs: ook gebruikt door eigenaarslot/slot.mjs (identiteit)
- scripts/klantmail.mjs (nu uitrol-en-bewaking via scripts/) dient alleen de klantmail en hoort bij klantportaal; beschreven in KPO-45

## learning

- scripts/learning.mjs: staat volgens de indeling bij uitrol-en-bewaking (scripts/), maar is alleen de beheeropdrachtregel van Learning (profiel, keurder, stage, batch, video's, vragen, push). Het is de enige manier om een profiel te maken. Kort beschreven als LRN-39
- learning/stof.mjs (de functie inLearning): de transactiehulp met learning.ik en learning.eigenaar wordt door uren, profiel-en-team, kantoor, hr en releases gebruikt; hij hoort eerder bij server of achtergrond dan bij de lesstof
- migraties/1015-nieuws-doel.sql (learning.nieuws_gelezen, learning.doel): de tabellen staan in het schema learning, maar alleen team/jedag.mjs gebruikt ze (profiel-en-team). Learning schrijft alleen regels in learning.nieuws

## mail-kern

- mail/cc-dagzin.js: wordt alleen gebruikt door mail/acties.mjs; hoort bij mail-weging-en-concepten
- gmail.mjs: de tweede Gmail-koppeling per persoon (concepten, Verzonden, pdf-delen, handtekening), vooral gebruikt door concepten, offertes, facturen en inkoop; hoort eerder bij mail-weging-en-concepten of een gedeelde Google-module
- mailweergave.js regels 542-597 (globalThis.conceptStapel): hoort bij mail-weging-en-concepten; de rest van het bestand bij mail-kern
- scripts/mail.mjs (beheer van DZT Mail: vlaggen, sleutel, verzonden, handtekening, push): niet in de bronnen van een mailmodule maar hoort volgens mij bij mail-kern

## mail-naar-werk

- mail/notion-todo.mjs (deel): voerActiesUit en maakOngedaan voeren alle mailacties uit (potlood, label, teamticket, afsluiting) en horen inhoudelijk bij mail-weging-en-concepten (de acties); hier wel beschreven (MLN-25 tot en met MLN-30) omdat het bestand in de opdracht stond
- mail/offertewijziging.mjs: maakt concepten en wordt aangeroepen door mail/acties.mjs en kantoor/motor.mjs; past ook bij mail-weging-en-concepten (concepten) of bij het Kantoor; hier beschreven als MLN-34 tot en met MLN-36
- mail/planblok.mjs (deel): feestdag, VRIJ, SPORT en WERKDAG zijn een gedeelde hulp die door ruim tien andere modules wordt gebruikt; beschreven als MLN-24

## mail-weging-en-concepten

- mail/weging.mjs (deel: vraagClaudeCli, cliTekst, vindClaude op regels 66-118): de centrale AI-aanroep die groei, learning, kantoor, werk, salesapp en server gebruiken; past bij achtergrond-en-ai (ACH), naast ai-route.mjs en privacyfilter.mjs
- mail/stil.mjs (deel: werkdagenTussen op regel 31): een algemene datumhulp die ook hr, orders, klanten en offboarding gebruiken; het past bij een gedeelde hulp en niet alleen bij mail
- mail/routes.mjs (de routes voor drafts, signatures, concepten, ai-draft, herinnering en waiting): toegewezen aan mail-kern maar met eigen logica van deze module (stand van Verstuur, rapportkeuring, Open concept); hier beschreven als ingang

## marketing-en-content

- scripts/marketing.mjs: staat in indeling.md bij uitrol-en-bewaking (map scripts/), maar start alleen de import uit Notion van marketing/import.mjs; hoort bij marketing-en-content (hier beschreven in MKT-18)
- sleutel-openai.mjs (hoofdmap): bewaart de OpenAI-sleutel alleen voor de Content Hub (sleutel-openai.mjs:1); hoort inhoudelijk bij marketing-en-content, alleen in koppelingen.md genoemd

## notities

- foto_verklein.py: hoort bij offertes (alleen aangeroepen door producten.mjs:215-218 voor productfoto's en tekeningen; foto_verklein.py:3-7)

## offertes

- sales/schermen.js:989-2037 (Geld, Analyse, Amex, Facturen, Factuur, Inkoop, Care-contracten) hoort bij facturen, bank-en-amex, inkoop en care
- sales/sales.js:88-101 (Bedrijf) hoort bij bedrijf; sales/sales.js:102-147 (Licenties) hoort bij project-uitvoering
- sales/schermen.js:2209-2238 (dossierKaart) hoort bij kantoor-hulp (routes in kantoor/dossier.mjs)
- sales/sales.js, sales.html en sales.css zijn de schil van heel Sales (Offertes, Orders, Geld, Bedrijf, Licenties), niet alleen van offertes
- foto_verklein.py staat bij notities, maar volgens de kop is het voor productfoto's en tekeningen van offertes; producten.mjs:218 roept het aan
- Het scherm Producten in app.js:2624-2841 (module command) hoort bij offertes
- De leveranciersroutes in producten.mjs:391-459 sturen de prijsaanvraag van het Kantoor aan en horen mogelijk bij kantoor-hulp

## orders-en-po

- po/pdftekst.py met pdfTekst in po/po.mjs: een algemeen hulpmiddel dat van een PDF tekst maakt. Het wordt ook gebruikt door offertes (sales.mjs:30), inkoop (inkoop/inkoop.mjs:187, server.mjs:1974) en licentie (licentie/licentie.mjs:397). Het past beter bij een gedeelde of platform-module dan bij alleen orders-en-po. Hier wel beschreven als ORD-21.
- leesEstimates en vanEstimate in po/po.mjs worden ook gebruikt door de import van een Harvest-estimate in offertes (sales.mjs:607-612). Ze zijn hier beschreven en in koppelingen.md genoemd; de import zelf hoort bij offertes.

## prive

- Geen bronbestand verkeerd ingedeeld. Wel verdeeld: het scherm van Dagelijks leren staat in learning.js en learning/ceo.mjs (module Learning), terwijl de routes in groei/leren.mjs staan (deze module)
- scripts/fit.mjs, scripts/groei.mjs, scripts/verbouwing.mjs en scripts/strategie.mjs (module Uitrol en bewaking) horen inhoudelijk bij Privé; ze zijn hier beschreven als PRV-02 en PRV-43

## project-documenten

- scripts/neryx-box.mjs: valt volgens de indeling onder uitrol-en-bewaking (scripts/), maar beheert de Neryx-boxen en de vlaggen neryx.doc en neryx.doc.schrijven; hoort bij project-documenten (beschreven als PDO-46)
- werk/engineering.mjs: valt onder projecten, maar al zijn routes (kabels, inlezen, xlsx, tekeningen-PDF) staan in werk/projectdoc.mjs; het wordt verder alleen gebruikt door scope/scope.mjs en voortgang/routes.mjs. Mogelijk hoort het bij project-documenten
- GET /api/projectdocrapport/:id staat in oplevering/oplevering.mjs (project-uitvoering), maar is de PDF-knop van de documentatie. De inhoud (installatieVan, rapportHtml) is hier beschreven als PDO-40, de route alleen als koppeling

## project-uitvoering

- scripts/oplevering.mjs (de schakelaar per project) staat via scripts/ bij uitrol-en-bewaking, maar hoort functioneel bij project-uitvoering (beschreven als PUI-11)
- scripts/licentie-import.mjs staat via scripts/ bij uitrol-en-bewaking, maar hoort functioneel bij project-uitvoering (beschreven als PUI-52)
- GET /api/projectdocrapport/:id staat in oplevering/oplevering.mjs, maar is grotendeels het installatierapport van project-documenten (PDO-40); hier alleen kort als PUI-20
- Het licentieoverzicht en de hand-invoer (GET/POST /api/licenties) zijn alleen voor de eigenaar op /sales#licenties (sales/sales.js); mogelijk eerder Sales dan project-uitvoering, ter beoordeling

## projecten

- werk/engineering.mjs: geen routes, alleen een rekenkern die werk/projectdoc.mjs gebruikt (plus leesXlsx voor scope/ en voortgang/); hoort bij project-documenten.
- werk/aanvulling.mjs (nu bij service): de prompt en keuring van Vul aan met AI op de projectpagina; hoort bij projecten. Service gebruikt er alleen verbodenVan en maskeer uit.
- werk/dubbel.mjs (nu bij service): geenDubbel en voegSamen voor projecten (ook klanten samenvoegen); hoort bij projecten, of deels bij klanten.
- werk/partner.mjs (nu bij service): de partnerkoppeling per project; hoort bij projecten.
- werk/overleg.mjs: Vraag update en de overdracht gelden ook voor tickets. Ze worden aangeboden via werk/routes.mjs en de CLAUDE.md-sectie staat onder Service. Het past mogelijk beter bij service; ik heb het hier volledig beschreven zoals de opdracht vraagt.

## regels-en-ketens

- scripts/ketens.mjs: staat in scripts/ (indeling: uitrol-en-bewaking) maar zet alleen de flags van deze module en draait droogloop en schaduw van de keten-rondes; hoort bij regels-en-ketens (beschreven als RGL-34)
- ketens/mailsync.mjs, functie sluitTodos (en todoMagDicht, offerteTodoOpen): zet todo's in Kleine to-do's op Done of Waiting na Klaar in DZT Mail en raakt geen keten; hoort inhoudelijk bij mail-naar-werk (wel beschreven als RGL-31)
- migraties/301-ketens.sql: maakt kantoor_recht, dat alleen door het Kantoor wordt gebruikt; hoort bij kantoor-motor (alleen genoemd in gegevens.md)

## rinkel

- scripts/rinkel.mjs: volgens indeling.md bij uitrol-en-bewaking (via scripts/), maar beheert alleen rinkel_sleutel en leest rinkel_gesprek; hoort bij rinkel. Is hier beschreven als RNK-07 tot en met RNK-09 en in koppelingen.md genoemd
- migraties/1082-rinkel.sql: hoort bij rinkel (tabellen rinkel_sleutel en rinkel_gesprek); niet als bron in de opdracht opgenomen, wel gelezen en beschreven

## samenwerking

- scripts/codex.mjs staat bij uitrol-en-bewaking, maar voert alle stappen van de publicatieroute van `codex/` uit (aanvraag, review, publiceer, terug, schakelaar); het hoort inhoudelijk bij samenwerking en is hier als SAM-05, 06, 09, 10 en 11 beschreven met de naam van de andere module erbij
- docs/handboek/uitrollen.md en docs/handboek/storingsdraaiboek.md staan bij samenwerking (map docs/), maar gaan inhoudelijk over uitrol-en-bewaking
- De overige documenten in docs/ en de secties van CLAUDE.md horen inhoudelijk bij andere modules; de toewijzing per bestand en per sectie staat in documentatie/docs-overzicht.md en documentatie/claude-md-secties.md

## schil

- dzt-schil.js bevat schermen waarvan de routes bij andere modules horen (feedback en check-in: kantoor-hulp; zoekvenster: zoeken-en-inbox; Vraag DZT: assistent-en-gesprek; ticketvenster: service; knop Volgende: home). Hier als scherm beschreven, de routes alleen in koppelingen.md; geen herindeling nodig, wel afstemmen met die modules
- De offline laag dztOffline in dzt-schil.js en schilwerker.js dienen alleen Home en Learning; de vlag portaal.offline en de bijbehorende pagina's en werkers horen bij home en learning. Hier beschreven als SCH-34 tot en met SCH-38
- manifest.json is alleen het manifest van Command (name 'DZT Command', gekoppeld in index.html:3); hoort inhoudelijk bij de module command. Hier kort beschreven als SCH-40
- care/rapport.css en docs/dzt-stijl-norm.md staan als vaste kopie in huisstijl/bron.json maar horen bij care en samenwerking; alleen in koppelingen genoemd

## server

- adresteller.mjs staat bij ritten-en-reiskosten, maar telt verzoeken per host en wordt alleen door het opstartblok van de server aangesloten (server.mjs:1770-1773, adresteller.mjs:1-4): hoort bij platform/server of uitrol-en-bewaking
- De routes voor accounts in server.mjs:751-829 (SRV-32) raken aan module identiteit en de stamdataroutes in server.mjs:831-919 (SRV-33) aan klanten en projecten; ze zijn hier beschreven omdat ze bij geen andere module in de bronnen staan (open-vragen.md punt 22)

## service

- werk/aanvulling.mjs: Vul aan met AI van de projectpagina; hoort bij projecten. Service gebruikt alleen verbodenVan en maskeer
- werk/dubbel.mjs: projecten en klanten samenvoegen (geenDubbel, voegSamen, voegKlantenSamen); hoort bij projecten of klanten
- werk/partner.mjs: de rol partner bij projecten; hoort bij projecten (Service gebruikt alleen isPartnerRol)
- werk/toets-template.mjs: projecttemplates en Vul aan met AI; hoort bij projecten
- werk/toets-partner.mjs: de rol partner; hoort bij projecten
- werk/toets-klantoverzicht.mjs: de tekst voor de klant op de projectpagina in scherm.js; hoort bij projecten
- werk/kern.mjs (deel): STANDAARD_FASES, PROJECTSOORTEN, kolomVan, blokkadesVan, tagsVan, ligtBij, urgentieSort, rapportVersie en verdeel horen bij projecten; de rest bij Service
- klus/templates.mjs (deel): projectTemplateTekst en fasesUitTemplate horen bij projecten

## uitrol-en-bewaking

- scripts/uren.mjs: hoort bij de module uren (daar al beschreven als URN-46)
- scripts/kantoor.mjs, scripts/kantoor-bericht.mjs, scripts/kantoor-leads.mjs, scripts/vraag.mjs: Kantoor en Vraag DZT
- scripts/mail.mjs, scripts/mail-tekstherstel.mjs, scripts/concept-meting.mjs: Mail
- scripts/werk.mjs, scripts/intake-droogloop.mjs, scripts/triage.mjs: Werk en Service
- scripts/opvolgen.mjs, scripts/sales-import.mjs, scripts/salesapp.mjs, scripts/webaanvraag.mjs: Sales
- scripts/droogloop-offertewijziging.mjs, scripts/offerte-versie-samenvoegen.mjs: offertes
- scripts/harvest-afkoppelen.mjs, scripts/harvest-betaald.mjs: harvest-en-overstap en facturen
- scripts/fit.mjs, scripts/groei.mjs, scripts/verbouwing.mjs: prive
- scripts/hr-plusmin.mjs, scripts/hr-vul.mjs: HR
- scripts/strategie.mjs: Strategie
- scripts/learning.mjs: Learning
- scripts/licentie-import.mjs, scripts/oplevering.mjs: project-uitvoering
- scripts/inkoop.mjs: inkoop
- scripts/deel.mjs: gedeeld-uit-whatsapp
- scripts/locatie.mjs: locatie
- scripts/marketing.mjs: Marketing
- scripts/ketens.mjs: ketens
- scripts/klantmail.mjs: klantportaal
- scripts/codex.mjs: samenwerking (de publicatieroute voor Codex)
- scripts/eigenaar-slot.mjs: identiteit (het tweede slot van de eigenaar)
- scripts/sleutel-mcp.mjs: geheimen-en-koppelingen of de MCP op afstand
- scripts/werknemers.mjs, scripts/meldingen.mjs, scripts/idee.mjs, scripts/rinkel.mjs, scripts/stemnotitie.mjs, scripts/neryx-box.mjs: de module van het gelijknamige onderdeel (AI-werknemers, meldingen, idee, rinkel, stemnotities, neryx)
- De bewaking van de GitHub-push staat in backup.mjs (regels 265-281) en de tweede luisteraar van de voordeur in server.mjs (1793-1805): hier wel beschreven (UIT-21, UIT-34), als melding dat ze buiten hun eigen bestand staan

## uren-mcp

- Geen bestand uit urenmcp/ hoort elders. Wel: inventaris/routes/urenmcp.md noemt bij urenmcp/mcp.mjs twee routes (regel 581 en 664) die aanroepen zijn van routes van de module projecten (werk/projecten.mjs:838 en :996)
- urenmcp/kenniszoek.mjs staat in deze module maar wordt ook door learning gebruikt (learning/kennis-export.mjs:15, learning/toets.mjs:1061); beschreven hier, genoemd in koppelingen.md
- Het blok 'Claude (koppeling)' in app.js:2907-2922 (limieten per persoon in Beheer) is hier beschreven (MCP-07, MCP-08); het bestand app.js hoort bij de module command

## vandaag-en-dag

- agenda.mjs (deels): de Google-koppelsoorten gmail en verstuur en maakPotlood dienen DZT Mail (mail-en-communicatie); de koppelroutes zelf staan in uren.mjs (uren). Lezen en vrije momenten zijn gedeeld door veel modules
- vandaag/takenlijst.mjs, vandaag/tekst.html en vandaag/tekst.js: de takenlijst is voor iedereen met werk.gebruiken of werk.eigen en hangt aan Mijn werk en het portaalicoon; past mogelijk beter bij werk of schil-en-home
- vandaag/doorzet.mjs: wordt ook gebruikt door het werkwoord naar in de chat (kantoor-motor); hier beschreven omdat het bestand in vandaag/ staat

## verlof

- urenapp/urenapp.js:1512-1604 (het scherm Verlof: toonVerlof, vOverzicht, vAanvraag, vPersoon, vJaarKiezer) en urenapp/urenapp.js:1682-1683, 1714 (#verlof en het menu-item) staan in een bronbestand van Uren maar horen functioneel bij verlof; in verlof beschreven, bij Uren alleen als koppeling te noemen

## verslag-en-opnames

- scripts/idee.mjs: ingedeeld bij uitrol-en-bewaking (via scripts/), maar dient alleen de idee-recorder (sleutels, stand, opnieuw, proef); hoort bij verslag-en-opnames. Hier toch beschreven als VSL-25 met die kanttekening.
- scripts/stemnotitie.mjs: ingedeeld bij uitrol-en-bewaking (via scripts/), maar dient alleen de stemnotities (laptopsleutels en stand); hoort bij verslag-en-opnames. Hier toch beschreven als VSL-20 met die kanttekening.

## werk-scherm

- werk/werk.webmanifest: in de indeling bij service, hoort bij werk-scherm (de servicewerker, de start, installeren en Delen naar DZT van de schil hangen ervan af; werk/sw.js:12, werk/toets-offline.mjs:195-198)
- werk/scherm.js bevat ook de schermen van klanten (686-922), gedeeld-uit-whatsapp (923-996), chat-en-teambord (4455-4771), project-documenten (2297-3218), project-uitvoering en inkoop (3666-3800); die modules hebben scherm.js niet in hun bronnen, daarom hier kort beschreven als WSC-25 tot en met WSC-30. Wijs die delen bij voorkeur expliciet toe in hun let_op

## werknemers-en-locatie

- scripts/werknemers.mjs: staat in scripts/ (uitrol-en-bewaking), maar is de enige beheerweg van deze module; hoort bij werknemers-en-locatie
- scripts/locatie.mjs: idem, hoort bij werknemers-en-locatie
- portaal/portaal.js regels 1759-1852 (werknemersScherm): het scherm van deze module staat in een bestand van home; bij deze module beschreven, bij home alleen als koppeling noemen

## zoeken-en-inbox

- inbox/inbox.js regels 360-408 (Wat is er nieuw, de release notes): het scherm staat in het bestand van de inbox, de routes in releases/ (module samenwerking); hier beschreven als ZOE-28
- portaal/portaal.js regels 970-1016 (het paneel Mijn todo's): staat in de map van module home en is het enige scherm van de eigen todo's; hier beschreven als ZOE-36
- migraties/1080, 1105, 1201, 1222, 1224 en 1254 (tabel inbox, inbox_meld en de triggers): vallen onder migraties/ (module datamodel) maar zijn de kern van de inbox; hier beschreven als ZOE-15 tot en met ZOE-20
- migraties/1129-shelf.sql wordt getoetst in eigentodo/toets.mjs maar hoort bij Werk (het project Shelf); niet beschreven
