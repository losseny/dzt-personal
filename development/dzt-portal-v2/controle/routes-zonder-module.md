# Controle: routes zonder module

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/controle.py`; overzicht in [controle.md](controle.md).

Routes in de code: 749. Niet teruggevonden in een module: 694.

Gezocht is op de letterlijke tekst van de route, of op het pad alleen. Een route die anders is opgeschreven telt hier als gemist.


## `acquisitie/routes.mjs`

- `GET /api/acquisitie`
- `POST /api/acquisitie`

## `amex/amex.mjs`

- `GET /api/amexbetaling`
- `GET /api/amexmaand`
- `GET /api/amexoverzicht`
- `GET /api/amexperioden`
- `POST /api/amexfleur`
- `POST /api/amexindelen`
- `POST /api/amexinstelling`
- `POST /api/amexvergoeding`
- `POST /api/amexvoorstel`
- `POST /api/amexvoorstelnee`

## `bank.mjs`

- `GET /api/banktransacties`
- `GET /api/geld`
- `GET /api/geldcategorieen`
- `GET /api/geldindelen`
- `POST /api/bankinvoer`
- `POST /api/banktransacties/:id/koppel`
- `POST /api/geldindelen`

## `bedrijf/bedrijf.mjs`

- `GET /api/bedrijf`

## `beveiliging/bot.mjs`

- `GET /api/beveiliging`
- `GET /api/projectdocsoftware/:id`
- `POST /api/beveiliging/:id/nee`
- `POST /api/beveiliging/:id/offerte`
- `PUT /api/projectdocsoftware/:id`

## `care.mjs`

- `GET /api/care`
- `GET /api/carereis`
- `GET /api/carestart/:id`
- `POST /api/care`
- `POST /api/care/:id/voorstel`
- `POST /api/carereis/:id/klaar`
- `PUT /api/care/:id`

## `care/rapport.mjs`

- `GET /api/carecontract/:id/welkom`
- `GET /api/carerapporten`
- `GET /api/carerapporten/:id`
- `GET /api/carerapporten/:id/pdf`
- `POST /api/carecontract/:id/welkom`
- `POST /api/carerapporten`
- `POST /api/carerapporten/:id/contract`
- `POST /api/carerapporten/:id/gecontroleerd`
- `POST /api/carerapporten/:id/goedkeuren`
- `POST /api/carerapporten/:id/heropen`
- `POST /api/carerapporten/:id/verstuur`
- `PUT /api/carerapporten/:id`

## `chat/routes.mjs`

- `GET /api/chat`
- `GET /api/chat/:id`
- `GET /api/chat/:id/scherm`
- `GET /api/chatkoppeling`
- `GET /api/chatkoppeling/:id`
- `POST /api/chat`
- `POST /api/chat/:id`
- `POST /api/chat/:id/koppelbaar`
- `POST /api/chat/:id/scherm`

## `codex/publicatie.mjs`

- `GET /api/codexpublicatie`
- `POST /api/codexpublicatie`

## `content/routes.mjs`

- `DELETE /api/content/:id`
- `GET /api/content`
- `GET /api/content/:id`
- `POST /api/content`
- `POST /api/content/:id/opnieuw`
- `POST /api/content/:id/opruimen`
- `POST /api/content/:id/render`
- `POST /api/content/:id/vertaal`
- `PUT /api/content/:id`

## `dag/routes.mjs`

- `GET /api/dag`
- `GET /api/dagtitels`
- `GET /api/denktank`
- `GET /api/klantbriefing/:id`
- `GET /api/meeting`
- `GET /api/meetingvoorbereiding`
- `GET /api/moment`
- `GET /api/overzicht`
- `GET /api/qr`
- `GET /api/reis`
- `GET /api/reisbijlage`
- `GET /api/routesteller`
- `GET /api/tegel`
- `POST /api/afstand`
- `POST /api/meeting`
- `POST /api/meetingvoorbereiding`
- `POST /api/naarhuis`
- `POST /api/onderweg`
- `POST /api/voorbereiding`

## `declaraties.mjs`

- `DELETE /api/declaraties/:id`
- `GET /api/bonopslag`
- `GET /api/declaraties/:id/bon`
- `POST /api/declaraties/:id/correctie`
- `POST /api/declaraties/:id/rit`
- `PUT /api/bonopslag`
- `PUT /api/declaraties/:id`

## `declaraties/bundel.mjs`

- `GET /api/bonakkoord`
- `POST /api/bonakkoord/:id`

## `deel/routes.mjs`

- `GET /api/gedeeld`
- `POST /api/gedeeld`
- `POST /api/gedeeld/:id/opnieuw`
- `POST /api/gedeeld/:id/ticket`
- `POST /api/gedeeld/:id/weg`

## `docmap/docmap.mjs`

- `POST /api/docmap/:id`

## `documenten/routes.mjs`

- `GET /api/projectdocument/:id/kopie`
- `GET /api/projectdocumenten/:id`
- `POST /api/projectdocumenten/:id`
- `PUT /api/projectdocument/:id`

## `eigentodo/routes.mjs`

- `DELETE /api/eigentodo/:id`
- `GET /api/eigentodo`
- `POST /api/eigentodo`
- `POST /api/eigentodo/:id/project`
- `PUT /api/eigentodo/:id`

## `facturen.mjs`

- `GET /api/factureerbaar`
- `GET /api/factureerbaar/:id`
- `GET /api/facturen`
- `GET /api/facturen/:id`
- `GET /api/facturen/:id/pdf`
- `GET /api/facturen/:id/proforma`
- `GET /api/facturenharvest`
- `GET /api/factuurexport`
- `GET /api/instellingen`
- `GET /api/povoorstellen`
- `POST /api/facturen`
- `POST /api/facturen/:id/annuleer`
- `POST /api/facturen/:id/betaling`
- `POST /api/facturen/:id/credit`
- `POST /api/facturen/:id/mailconcept`
- `POST /api/facturen/:id/mailcontrole`
- `POST /api/facturen/:id/overdracht`
- `POST /api/facturen/:id/proformaconcept`
- `POST /api/facturen/:id/uitgeven`
- `POST /api/harvestbetaling`
- `POST /api/povoorstellen/:id/ja`
- `POST /api/povoorstellen/:id/nee`
- `PUT /api/facturen/:id`
- `PUT /api/facturen/:id/klant`
- `PUT /api/instellingen`

## `financien/routes.mjs`

- `GET /api/financien`
- `GET /api/financienkort`
- `POST /api/financien`
- `POST /api/financienhistorie`

## `fit/routes.mjs`

- `GET /api/fit`
- `GET /api/fitexport`
- `POST /api/fit`

## `groei/leren.mjs`

- `GET /api/leren`
- `GET /api/leren/:id`
- `GET /api/leren/:id/werkblok`
- `GET /api/lerenkort`
- `POST /api/leren`
- `POST /api/leren/:id/vraag`
- `POST /api/leren/:id/werkblok`

## `groei/rapport.mjs`

- `GET /api/groeirapport`

## `groei/routes.mjs`

- `GET /api/groei`
- `POST /api/groei`

## `hr/routes.mjs`

- `GET /api/hr`
- `GET /api/hr/:id`
- `GET /api/hritem/:id/bestand`
- `POST /api/hr`
- `POST /api/hr/:id/item`
- `PUT /api/hr/:id`
- `PUT /api/hritem/:id`

## `huisstijl/routes.mjs`

- `GET /api/huisstijl`
- `GET /api/stijldocumenten`
- `GET /api/stijldocumenten/:id/pdf`
- `POST /api/stijldocumenten`
- `POST /api/stijlmail`

## `inbox/routes.mjs`

- `GET /api/inbox`
- `POST /api/inbox`

## `inkoop/inkoop.mjs`

- `GET /api/inkoop`
- `GET /api/inkoop/:id/bijlage`
- `GET /api/inkoopproject/:id`
- `POST /api/inkoop/:id/iban`
- `POST /api/inkoop/:id/pdf`
- `POST /api/inkoop/:id/status`
- `POST /api/inkoop/:id/velden`
- `POST /api/inkoopbatch`
- `POST /api/inkoopbetalen`
- `POST /api/inkoopexact`
- `POST /api/inkoopproject`
- `POST /api/inkoopverversen`

## `inkooporder/inkooporder.mjs`

- `GET /api/inkooporder/:id/pdf`
- `GET /api/inkooporders/:id`
- `GET /api/inkoopordertaak/:id`
- `POST /api/inkooporder/:id/intrekken`
- `POST /api/inkoopordertaak/:id`

## `kantoor/dashboardkeuze.mjs`

- `GET /api/dashboardkeuze`
- `POST /api/dashboardkeuze`

## `kantoor/dossier.mjs`

- `GET /api/offertes/:id/dossier`
- `POST /api/offertes/:id/dossier`

## `kantoor/feedback.mjs`

- `GET /api/feedbackbeeld`
- `POST /api/feedbackantwoord`
- `POST /api/feedbackstand`

## `kantoor/routes.mjs`

- `GET /api/kantoor`
- `POST /api/kantoor`

## `kantoor/tips.mjs`

- `GET /api/boardtips`
- `POST /api/boardtips`

## `kantoor/vraag.mjs`

- `GET /api/vraag`
- `POST /api/vraag`

## `kantoorscherm/routes.mjs`

- `GET /api/aanwezigheid`
- `GET /api/dashboard`
- `POST /api/aanwezigheid`

## `ketens/routes.mjs`

- `GET /api/ketenplan`
- `GET /api/ketens`
- `POST /api/ketens`

## `klaargezet.mjs`

- `GET /api/klaargezet`
- `GET /api/klaargezet/:id`

## `klanten/documenten.mjs`

- `DELETE /api/documenten/:id`
- `GET /api/documenten/:id/pdf`
- `GET /api/klanten/:id/documenten`
- `POST /api/documenten`

## `klanten/nieuw.mjs`

- `GET /api/nieuweklant`
- `POST /api/nieuweklant`
- `POST /api/nieuweklantnee`

## `klanten/routes.mjs`

- `GET /api/klanten`
- `GET /api/klanten/:id`
- `GET /api/klanten/:id/contact`
- `GET /api/klanten/:id/logo`
- `POST /api/klanten/:id/contact`
- `POST /api/klanten/:id/profiel`
- `POST /api/klanten/:id/samenvoegen`
- `POST /api/werkklant/:id/technisch`

## `klanten/team.mjs`

- `GET /api/werkklant/:id`
- `GET /api/werkklant/:id/document`
- `GET /api/werkklant/:id/feiten`
- `GET /api/werkklant/:id/logo`
- `GET /api/werkklanten`
- `POST /api/werkklant/:id/documenthtml`
- `POST /api/werkklant/:id/documentzicht`

## `klantportaal/routes.mjs`

- `GET /api/klanttoegang`
- `GET /api/mijndocument/:id`
- `GET /api/mijnfactuur/:id`
- `GET /api/mijnmodel/:id`
- `GET /api/mijnofferte/:id`
- `GET /api/mijnsysteemdoc/:id`
- `GET /api/mijntekening/:id`
- `POST /api/klanttoegang`
- `POST /api/klanttoegang/:id/afmelden`
- `POST /api/klanttoegang/:id/intrekken`
- `POST /api/klanttoegang/:id/uitnodiging`
- `POST /api/klanttoegang/:id/uitnodigingmail`
- `POST /api/mijnakkoord`
- `POST /api/mijnreactie`
- `POST /api/mijnvoorkeur`
- `POST /api/mijnvraag`
- `POST /api/mijnwachtwoord`
- `POST /api/projectkabels/:id`
- `POST /api/zendingen`
- `PUT /api/zending/:id`

## `klus/templates.mjs`

- `GET /api/klus`
- `POST /api/klus`

## `koppeling.mjs`

- `GET /api/koppelingen`
- `GET /api/notiondeals`
- `POST /api/koppelen`
- `POST /api/koppelingen`

## `learning/kennis-aanpassen.mjs`

- `POST /api/learningkennisaanpassen`

## `learning/kennis.mjs`

- `GET /api/learningkennis`
- `GET /api/learningkennisbeeld`
- `GET /api/learningkennisbijlage`
- `GET /api/learningkennisbijlagen`
- `GET /api/learningkennisexport`
- `POST /api/learningkennisbijlage`
- `POST /api/learningkennisbijlage/:id/vervallen`
- `POST /api/learningkennisschrijf`
- `POST /api/learningkennisvraag`

## `learning/routes.mjs`

- `GET /api/learning`
- `GET /api/learning/:id`
- `GET /api/learningals/:id`
- `GET /api/learningfoto/:id`
- `GET /api/learningpush`
- `GET /api/learningstagepdf`
- `GET /api/learningstagepdf/:id`
- `GET /api/learningstatus`
- `POST /api/learning`
- `POST /api/learning/:id/vraag`
- `POST /api/learningpush`

## `licentie/licentie.mjs`

- `GET /api/licenties`
- `POST /api/licenties`

## `locatie/routes.mjs`

- `GET /api/aanwezig`

## `mail/mailronde.mjs`

- `GET /api/mailronde`
- `POST /api/mailronde/:id/verplaats`

## `mail/regeltabel.mjs`

- `DELETE /api/mailregels/:id`
- `GET /api/mailregels`
- `POST /api/mailregels`
- `POST /api/mailregels/:id/stand`
- `POST /api/mailregelvolgorde`

## `mail/routes.mjs`

- `DELETE /push/:id`
- `GET /board`
- `GET /concepten`
- `GET /concepten/oud`
- `GET /concepten/zoek`
- `GET /drafts`
- `GET /drafts/:id`
- `GET /gmail/oauth/callback`
- `GET /inbox`
- `GET /mailboxes`
- `GET /mailboxes/:id/labels`
- `GET /mailboxes/:id/status`
- `GET /push`
- `GET /relaties`
- `GET /signatures`
- `GET /threads/:id`
- `GET /threads/:id/tickets`
- `GET /vangnet`
- `GET /waiting`
- `GET /werkblok`
- `GET /werklijst`
- `GET /work-items`
- `PATCH /drafts/:id`
- `PATCH /signatures/:id`
- `POST /attachments`
- `POST /concepten/bewaar`
- `POST /concepten/herschrijf`
- `POST /concepten/toon`
- `POST /concepten/verberg`
- `POST /drafts`
- `POST /drafts/:id/discard`
- `POST /drafts/:id/gmail`
- `POST /drafts/:id/signature`
- `POST /mailboxes`
- `POST /mailboxes/:id/disconnect`
- `POST /mailboxes/:id/labels`
- `POST /mailboxes/:id/oauth/start`
- `POST /mailboxes/:id/sync`
- `POST /push`
- `POST /signatures`
- `POST /threads/:id/acknowledge`
- `POST /threads/:id/actions/undo`
- `POST /threads/:id/ai-draft`
- `POST /threads/:id/classification`
- `POST /threads/:id/done`
- `POST /threads/:id/folder`
- `POST /threads/:id/herinnering`
- `POST /threads/:id/linear`
- `POST /threads/:id/project`
- `POST /threads/:id/projectvoorstel`
- `POST /threads/:id/projectvoorstel/beslis`
- `POST /threads/:id/read`
- `POST /threads/:id/route`
- `POST /threads/:id/time-entries`
- `POST /threads/:id/unread`
- `POST /threads/:id/werkitems`
- `POST /threads/:id/work-items`
- `POST /vangnet/vergelijk`
- `POST /werkblok`
- `POST /werkblok/weg`
- `POST /werkitems/:id`
- `POST /werkitems/:id/agenda`
- `POST /werkitems/:id/ongedaan`
- `POST /work-items/:id/done`

## `marketing/routes.mjs`

- `DELETE /api/marketing/:id`
- `DELETE /api/marketingbeeld/:id`
- `GET /api/marketing`
- `GET /api/marketing/:id`
- `GET /api/marketingbeeld/:id`
- `GET /api/marketingleden`
- `GET /api/marketingvideo`
- `POST /api/marketing`
- `POST /api/marketing/:id/beeld`
- `POST /api/marketing/:id/status`
- `POST /api/marketingleden`
- `POST /api/marketingpilaren`
- `PUT /api/marketing/:id`
- `PUT /api/marketingpilaren/:id`

## `notion-notities.mjs`

- `GET /api/notionnotities`
- `PUT /api/notionnotities`

## `notities.mjs`

- `DELETE /api/notities/:id`
- `GET /api/klanten/:id/dossier`
- `GET /api/notities`
- `GET /api/notities/:id`
- `GET /api/voorbereiden/:id`
- `POST /api/dossier/:id`
- `POST /api/notitiefoto`
- `POST /api/notities`
- `POST /api/notities/:id/aanvullen`
- `POST /api/notities/:id/dossier`
- `POST /api/notities/:id/terug`
- `POST /api/notities/:id/todo`
- `POST /api/notities/:id/vragen`
- `PUT /api/notities/:id`

## `offboarding/routes.mjs`

- `GET /api/offboarding`
- `POST /api/offboarding`

## `ontvangst/ontvangst.mjs`

- `GET /api/ontvangst`
- `GET /api/ontvangst/:id/foto`
- `POST /api/ontvangst/:id/koppel`
- `POST /api/ontvangst/:id/ongedaan`
- `POST /api/ontvangst/:id/weg`
- `POST /api/ontvangstbinnen`

## `oplevering/akkoord.mjs`

- `GET /api/oplevering/:id/uitnodigingen`
- `POST /api/oplevering/:id/uitnodigen`

## `oplevering/oplevering.mjs`

- `GET /api/oplevering/:id`
- `GET /api/oplevering/:id/pdf`
- `GET /api/projectdocrapport/:id`
- `POST /api/oplevering/:id/afronden`
- `POST /api/oplevering/:id/heropen`
- `POST /api/oplevering/:id/punten`
- `POST /api/oplevering/:id/tekenen`
- `PUT /api/oplevering/:id`
- `PUT /api/oplevering/:id/punt`

## `opvolgen/routes.mjs`

- `GET /api/opvolgen`
- `POST /api/opvolgen`

## `orders/orders.mjs`

- `GET /api/orders`
- `POST /api/orderinkoop/:id/ongedaan`
- `POST /api/orders/:id/inkooptaken`
- `POST /api/orders/:id/po`
- `POST /api/orders/:id/project`

## `overstap.mjs`

- `GET /api/overstap`

## `pakbon/pakbon.mjs`

- `GET /api/pakbon/:id/getekend`
- `GET /api/pakbon/:id/pdf`
- `GET /api/pakbonnen`
- `GET /api/pakbonnen/:id`
- `POST /api/pakbon/:id/getekend`
- `POST /api/pakbonnen/:id`

## `producten.mjs`

- `GET /api/leveranciers`
- `GET /api/prijsregels`
- `GET /api/producten`
- `GET /api/producten/:id`
- `GET /api/producten/:id/foto`
- `GET /api/productrollen`
- `POST /api/leveranciercontacten`
- `POST /api/leveranciers`
- `POST /api/prijsregels`
- `POST /api/producten`
- `POST /api/producten/:id/prijs`
- `POST /api/productrollen`
- `PUT /api/leveranciercontacten/:id`
- `PUT /api/producten/:id`
- `PUT /api/producten/:id/media`

## `profiel/routes.mjs`

- `DELETE /api/profielfoto`
- `DELETE /api/profielfoto/:id`
- `GET /api/profiel`
- `GET /api/profiel/:id`
- `GET /api/profielen`
- `GET /api/profielfoto/:id`
- `POST /api/profielfoto`
- `PUT /api/profiel`

## `regels/routes.mjs`

- `GET /api/regels`
- `POST /api/regels`

## `reiskosten.mjs`

- `GET /api/projectreiskosten/:id`
- `GET /api/projectreiskosten/:id/overzicht`
- `POST /api/projectreiskosten/:id/gepland`
- `POST /api/projectreiskosten/:id/gepland-weg`
- `PUT /api/projectreiskosten/:id`

## `releases/releases.mjs`

- `GET /api/releases`
- `POST /api/releases`

## `ritnalopen.mjs`

- `GET /api/ritnalopen`

## `ritten.mjs`

- `DELETE /api/ritten/:id`
- `GET /api/ritdoorbelasting`
- `GET /api/ritexport`
- `GET /api/ritexport/:id/csv`
- `GET /api/rittarieven`
- `GET /api/rittenoverzicht`
- `GET /api/ritvergoeding`
- `POST /api/amexinvoer`
- `POST /api/amexkoppel`
- `POST /api/ritdoorbelasting`
- `POST /api/ritexport`
- `POST /api/ritexport/:id/verwerkt`
- `POST /api/rittarieven`
- `POST /api/ritten/:id/correctie`
- `PUT /api/ritten/:id`

## `sales.mjs`

- `DELETE /api/offertelessen/:id`
- `DELETE /api/offertes/:id`
- `DELETE /api/offertetekeningen/:id`
- `GET /api/conceptoffertes`
- `GET /api/conceptoffertes/:id`
- `GET /api/conceptoffertes/:id/pdf`
- `GET /api/offertelessen`
- `GET /api/offertes`
- `GET /api/offertes/:id`
- `GET /api/offertes/:id/html`
- `GET /api/offertes/:id/pdf`
- `GET /api/offertetekeningen/:id`
- `POST /api/offerteconcept`
- `POST /api/offerteimport`
- `POST /api/offertelessen`
- `POST /api/offertes`
- `POST /api/offertes/:id/bewerkbaar`
- `POST /api/offertes/:id/koppeling`
- `POST /api/offertes/:id/mailconcept`
- `POST /api/offertes/:id/mailcontrole`
- `POST /api/offertes/:id/pdf`
- `POST /api/offertes/:id/review`
- `POST /api/offertes/:id/schema`
- `POST /api/offertes/:id/status`
- `POST /api/offertes/:id/tekeningen`
- `POST /api/offertevoorbeeld`
- `POST /api/offertewizard`
- `PUT /api/offertes/:id`

## `salesapp/routes.mjs`

- `GET /api/salesapp`
- `POST /api/salesappdeal`

## `salesdb/kansen.mjs`

- `GET /api/kansen`
- `GET /api/kansen/:id`
- `GET /api/kansklanten`
- `POST /api/kansen`
- `POST /api/kansen/:id/actie`
- `POST /api/kansen/:id/contact`
- `POST /api/kansen/:id/notitie`
- `PUT /api/kansen/:id`

## `scherm/routes.mjs`

- `GET /api/gespreknotities`
- `GET /api/project`
- `POST /api/gespreknotities`
- `POST /api/scherm`

## `scope/scope.mjs`

- `GET /api/projectscope/:id`

## `sectie/sectie.mjs`

- `GET /api/sectie`

## `seizoen/routes.mjs`

- `GET /api/seizoen`
- `POST /api/seizoen`

## `server.mjs`

- `DELETE /api/gebruikers/:id`
- `GET /api/achtergrond`
- `GET /api/audit`
- `GET /api/learningceo`
- `POST /api/gebruikers`
- `POST /api/gebruikers/:id/ontkoppel`
- `POST /api/gebruikers/:id/toegang`
- `POST /api/klanten`
- `POST /api/projecten`
- `POST /api/taken`
- `PUT /api/gebruikers/:id`
- `PUT /api/klanten/:id`
- `PUT /api/projecten/:id`

## `stemnotitie/routes.mjs`

- `POST /api/notities/:id/stem`

## `strategie/routes.mjs`

- `GET /api/strategie`
- `POST /api/strategie`
- `PUT /api/strategie/:id`

## `team/jedag.mjs`

- `GET /api/jedag`
- `GET /api/team`
- `POST /api/jedag`

## `teambord/routes.mjs`

- `GET /api/teambord`
- `GET /api/teambordsync`
- `POST /api/teambord`

## `triage/routes.mjs`

- `GET /api/triage`

## `urenmcp/limieten.mjs`

- `GET /api/mcplimiet/:id`
- `PUT /api/mcplimiet/:id`

## `urenmcp/mcp.mjs`

- `POST /api/projectstappen/:id/opmerkingen`
- `PUT /api/projectstappen/:id`

## `vandaag/doorzet.mjs`

- `POST /api/doorzetten`

## `vandaag/open.mjs`

- `GET /api/open`
- `POST /api/open`

## `vandaag/takenlijst.mjs`

- `GET /api/takenlijst`
- `POST /api/takenlijst`

## `vandaag/todo.mjs`

- `GET /api/todo`
- `POST /api/todo`

## `verbouwing/routes.mjs`

- `GET /api/verbouwing`
- `POST /api/verbouwing`

## `verlof/routes.mjs`

- `POST /api/verlof/:id`

## `volgende/volgende.mjs`

- `GET /api/volgende`

## `voortgang/routes.mjs`

- `GET /api/voortgang/:id`
- `POST /api/voortgang/:id/bijwerken`
- `POST /api/voortgang/:id/status`
- `PUT /api/voortgang/:id/bron`

## `vraagdzt/vraag.mjs`

- `GET /api/vraagdztboom`
- `GET /api/vraagdztregels`
- `GET /api/werk/:id/weten`
- `POST /api/vraagdzt`
- `POST /api/vraagdzt/:id/ai`
- `POST /api/vraagdztduim`
- `POST /api/vraagdztregel`

## `webaanvraag/aanvraag.mjs`

- `POST /api/webaanvraag`

## `webofferte/link.mjs`

- `POST /api/offertelinks/:id/intrek`
- `POST /api/offertes/:id/links`

## `webofferte/webofferte.mjs`

- `POST /api/offertes/:id/meekijker`
- `POST /api/offertes/:id/web`
- `POST /api/offertes/:id/webantwoord`
- `POST /api/offertes/:id/webupload`
- `POST /api/webuploads/:id/publiceer`

## `werk/escalatie.mjs`

- `GET /api/supportdienst`
- `PUT /api/supportdienst`

## `werk/overleg.mjs`

- `GET /api/werkoverdracht`
- `GET /api/werkupdate`
- `GET /api/werkupdates`
- `POST /api/werkoverdracht`
- `POST /api/werkoverdracht/:id/keuze`
- `POST /api/werkupdate`
- `POST /api/werkupdate/:id/antwoord`
- `PUT /api/werkoverdracht/:id`

## `werk/projectauto.mjs`

- `GET /api/projectaandacht`
- `POST /api/projectauto/:id`

## `werk/projectdoc.mjs`

- `DELETE /api/projectdocfoto/:id`
- `DELETE /api/projectdockabel/:id`
- `DELETE /api/projectdocmodel/:id`
- `DELETE /api/projectdocpunt/:id`
- `DELETE /api/projectdocrij/:id`
- `DELETE /api/projectdoctekening/:id`
- `GET /api/projectdoc/:id`
- `GET /api/projectdoc/:id/verbindingen`
- `GET /api/projectdocengineering/:id`
- `GET /api/projectdocfoto/:id`
- `GET /api/projectdockabellijst/:id`
- `GET /api/projectdockabels/:id`
- `GET /api/projectdocmodel/:id`
- `GET /api/projectdocpunt/:id/geschiedenis`
- `GET /api/projectdocrij/:id/geschiedenis`
- `GET /api/projectdocrij/:id/storingen`
- `GET /api/projectdocschema/:id`
- `GET /api/projectdoctekening/:id`
- `GET /api/projectdoctekeningen/:id`
- `POST /api/projectdoc/:id`
- `POST /api/projectdoc/:id/sessieeinde`
- `POST /api/projectdocengineering/:id`
- `POST /api/projectdocgevonden/:id`
- `POST /api/projectdockabels/:id`
- `POST /api/projectdocmelding/:id`
- `POST /api/projectdocpunt/:id`
- `POST /api/projectdocrij/:id/foto`
- `POST /api/projectdocrij/:id/verbind`
- `POST /api/projectdocrij/:id/vervang`
- `POST /api/projectdocrij/:id/voorklant`
- `POST /api/projectdocrij/:id/wachtwoord`
- `POST /api/projectdoctekeningen/:id`
- `PUT /api/projectdockabel/:id`
- `PUT /api/projectdockabels/:id`
- `PUT /api/projectdocmodel/:id`
- `PUT /api/projectdocpunt/:id`
- `PUT /api/projectdocrij/:id`
- `PUT /api/projectdoctekening/:id`

## `werk/projecten.mjs`

- `DELETE /api/projectfases/:id`
- `DELETE /api/projectstappen/:id`
- `GET /api/projectstappen`
- `GET /api/projectstappen/:id/foto`
- `GET /api/projectstappen/:id/kennis`
- `GET /api/projectstappen/:id/opmerkingen`
- `GET /api/projectstappen/:id/uren`
- `GET /api/projecttemplates`
- `GET /api/werkprojecten`
- `GET /api/werkprojecten/:id`
- `POST /api/projectfases/:id/af`
- `POST /api/projectstappen/:id/af`
- `POST /api/projectstappen/:id/escaleer`
- `POST /api/projectstappen/:id/opmerkingen`
- `POST /api/projectvoorstellen/:id`
- `POST /api/werkprojecten`
- `POST /api/werkprojecten/:id/aanvulling`
- `POST /api/werkprojecten/:id/afronden`
- `POST /api/werkprojecten/:id/fases`
- `POST /api/werkprojecten/:id/fasestand`
- `POST /api/werkprojecten/:id/klantdocument`
- `POST /api/werkprojecten/:id/klantdocumentweg`
- `POST /api/werkprojecten/:id/klantdocumentzicht`
- `POST /api/werkprojecten/:id/kolom`
- `POST /api/werkprojecten/:id/partner`
- `POST /api/werkprojecten/:id/samenvoegen`
- `POST /api/werkprojecten/:id/soort`
- `POST /api/werkprojecten/:id/stappen`
- `POST /api/werkprojecten/:id/template`
- `POST /api/werkprojecten/:id/vantemplate`
- `PUT /api/projectfases/:id`
- `PUT /api/projectstappen/:id`
- `PUT /api/werkprojecten/:id`

## `werk/projectlog.mjs`

- `GET /api/projectlog/:id`
- `POST /api/projectlog/:id`
- `POST /api/projectlog/:id/ongedaan`
- `PUT /api/projectlog/:id/rapport`

## `werk/projectnotitie.mjs`

- `GET /api/projectmeetingrapport/:id`
- `GET /api/projectmeetings/:id`
- `GET /api/projectnotities/:id`
- `POST /api/projectmeetings/:id`
- `POST /api/projectmeetings/:id/afspraak`
- `POST /api/projectnotitie/:id/opnieuw`
- `POST /api/projectnotitie/:id/verwerkt`
- `POST /api/projectnotities/:id`
- `PUT /api/projectnotitie/:id`

## `werk/routes.mjs`

- `GET /api/mijnwerk`
- `GET /api/werk`
- `GET /api/werk/:id`
- `GET /api/werk/:id/bijlage`
- `GET /api/werk/:id/foto`
- `GET /api/werkcijfers`
- `GET /api/werkdev`
- `GET /api/werklabels`
- `GET /api/werkterugkerend`
- `GET /api/werkwie`
- `POST /api/werk`
- `POST /api/werk/:id/contact`
- `POST /api/werk/:id/heropen`
- `POST /api/werk/:id/opmerking`
- `POST /api/werk/:id/oppakken`
- `POST /api/werk/:id/sluit`
- `POST /api/werk/:id/stagepool`
- `POST /api/werk/:id/timer`
- `POST /api/werk/:id/uitleg`
- `POST /api/werk/:id/uren`
- `POST /api/werkbulk`
- `POST /api/werklabels`
- `POST /api/werkterugkerend`
- `PUT /api/werk/:id`
- `PUT /api/werklabels/:id`
- `PUT /api/werkterugkerend/:id`

## `werk/storing.mjs`

- `GET /api/werkstoringen`
- `POST /api/werkstoringen/:id/ticket`

## `werk/support.mjs`

- `GET /api/werk/:id/kennis`
- `GET /api/werkintake`
- `GET /api/werkruis`
- `POST /api/werk/:id/antwoord`
- `POST /api/werkruis/:id/ticket`

## `werk/troubleshoot.mjs`

- `GET /api/werk/:id/troubleshoot`
- `POST /api/werk/:id/troubleshoot`
- `POST /api/werk/:id/troubleshootartikel`

## `werknemers/routes.mjs`

- `GET /api/werknemers`

## `wieiswaar/routes.mjs`

- `GET /api/wieiswaar`

## `wispr/lezer.mjs`

- `GET /api/wisprkoppel`
- `GET /api/wisprterug`

## `zoek/zoek.mjs`

- `GET /api/zoek`
