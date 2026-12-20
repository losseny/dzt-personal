# Controle: routes zonder module

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `scripts/controle.py`; overzicht in [controle.md](controle.md).

Routes in de code: 749. Niet teruggevonden in een module: 394.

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
- `POST /api/banktransacties/:id/koppel`
- `POST /api/geldindelen`

## `bedrijf/bedrijf.mjs`

- `GET /api/bedrijf`

## `care.mjs`

- `GET /api/carereis`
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

- `GET /api/chat/:id/scherm`
- `GET /api/chatkoppeling`
- `GET /api/chatkoppeling/:id`
- `POST /api/chat/:id/koppelbaar`
- `POST /api/chat/:id/scherm`

## `content/routes.mjs`

- `POST /api/content/:id/opnieuw`
- `POST /api/content/:id/opruimen`
- `POST /api/content/:id/render`
- `POST /api/content/:id/vertaal`

## `dag/routes.mjs`

- `GET /api/denktank`
- `GET /api/moment`
- `GET /api/qr`
- `GET /api/reis`
- `GET /api/reisbijlage`
- `GET /api/routesteller`
- `GET /api/tegel`
- `POST /api/voorbereiding`

## `declaraties.mjs`

- `GET /api/bonopslag`
- `GET /api/declaraties/:id/bon`
- `POST /api/declaraties/:id/correctie`
- `POST /api/declaraties/:id/rit`
- `PUT /api/bonopslag`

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

## `facturen.mjs`

- `GET /api/factureerbaar`
- `GET /api/factureerbaar/:id`
- `GET /api/facturen/:id/pdf`
- `GET /api/facturen/:id/proforma`
- `GET /api/factuurexport`
- `GET /api/instellingen`
- `GET /api/povoorstellen`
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
- `PUT /api/facturen/:id/klant`
- `PUT /api/instellingen`

## `fit/routes.mjs`

- `GET /api/fitexport`

## `groei/leren.mjs`

- `GET /api/leren/:id/werkblok`
- `GET /api/lerenkort`
- `POST /api/leren/:id/werkblok`

## `groei/rapport.mjs`

- `GET /api/groeirapport`

## `inkoop/inkoop.mjs`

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
- `POST /api/inkooporder/:id/intrekken`

## `kantoor/dossier.mjs`

- `GET /api/offertes/:id/dossier`
- `POST /api/offertes/:id/dossier`

## `kantoor/tips.mjs`

- `GET /api/boardtips`
- `POST /api/boardtips`

## `ketens/routes.mjs`

- `GET /api/ketenplan`

## `klanten/documenten.mjs`

- `DELETE /api/documenten/:id`
- `GET /api/documenten/:id/pdf`
- `GET /api/klanten/:id/documenten`

## `klanten/routes.mjs`

- `GET /api/klanten/:id/contact`
- `GET /api/klanten/:id/logo`
- `POST /api/klanten/:id/contact`
- `POST /api/klanten/:id/profiel`
- `POST /api/klanten/:id/samenvoegen`

## `klanten/team.mjs`

- `POST /api/werkklant/:id/documentzicht`

## `klantportaal/routes.mjs`

- `GET /api/mijndocument/:id`
- `GET /api/mijnfactuur/:id`
- `GET /api/mijnmodel/:id`
- `GET /api/mijnofferte/:id`
- `GET /api/mijnsysteemdoc/:id`
- `GET /api/mijntekening/:id`
- `POST /api/klanttoegang/:id/afmelden`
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

## `learning/kennis.mjs`

- `GET /api/learningkennisexport`
- `POST /api/learningkennisbijlage/:id/vervallen`
- `POST /api/learningkennisvraag`

## `learning/routes.mjs`

- `GET /api/learningals/:id`
- `GET /api/learningfoto/:id`
- `GET /api/learningpush`
- `GET /api/learningstagepdf`
- `GET /api/learningstagepdf/:id`
- `POST /api/learningpush`

## `licentie/licentie.mjs`

- `GET /api/licenties`
- `POST /api/licenties`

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

- `GET /concepten/zoek`
- `GET /gmail/oauth/callback`
- `GET /mailboxes/:id/labels`
- `GET /mailboxes/:id/status`
- `GET /relaties`
- `GET /signatures`
- `GET /threads/:id/tickets`
- `GET /vangnet`
- `GET /waiting`
- `GET /werkblok`
- `GET /work-items`
- `PATCH /signatures/:id`
- `POST /attachments`
- `POST /concepten/toon`
- `POST /concepten/verberg`
- `POST /drafts/:id/signature`
- `POST /mailboxes/:id/disconnect`
- `POST /mailboxes/:id/labels`
- `POST /mailboxes/:id/oauth/start`
- `POST /mailboxes/:id/sync`
- `POST /signatures`
- `POST /threads/:id/acknowledge`
- `POST /threads/:id/actions/undo`
- `POST /threads/:id/ai-draft`
- `POST /threads/:id/classification`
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

- `DELETE /api/marketingbeeld/:id`
- `GET /api/marketingbeeld/:id`
- `GET /api/marketingleden`
- `GET /api/marketingvideo`
- `POST /api/marketingleden`
- `POST /api/marketingpilaren`
- `PUT /api/marketingpilaren/:id`

## `notion-notities.mjs`

- `GET /api/notionnotities`
- `PUT /api/notionnotities`

## `notities.mjs`

- `GET /api/klanten/:id/dossier`

## `offboarding/routes.mjs`

- `GET /api/offboarding`
- `POST /api/offboarding`

## `ontvangst/ontvangst.mjs`

- `GET /api/ontvangst/:id/foto`
- `POST /api/ontvangst/:id/koppel`
- `POST /api/ontvangst/:id/ongedaan`
- `POST /api/ontvangst/:id/weg`

## `oplevering/akkoord.mjs`

- `GET /api/oplevering/:id/uitnodigingen`
- `POST /api/oplevering/:id/uitnodigen`

## `oplevering/oplevering.mjs`

- `GET /api/oplevering/:id/pdf`
- `GET /api/projectdocrapport/:id`
- `POST /api/oplevering/:id/afronden`
- `POST /api/oplevering/:id/heropen`
- `POST /api/oplevering/:id/punten`
- `PUT /api/oplevering/:id/punt`

## `opvolgen/routes.mjs`

- `GET /api/opvolgen`
- `POST /api/opvolgen`

## `orders/orders.mjs`

- `POST /api/orderinkoop/:id/ongedaan`
- `POST /api/orders/:id/inkooptaken`
- `POST /api/orders/:id/po`
- `POST /api/orders/:id/project`

## `overstap.mjs`

- `GET /api/overstap`

## `pakbon/pakbon.mjs`

- `GET /api/pakbon/:id/pdf`
- `GET /api/pakbonnen`
- `GET /api/pakbonnen/:id`
- `POST /api/pakbonnen/:id`

## `producten.mjs`

- `GET /api/leveranciers`
- `GET /api/prijsregels`
- `GET /api/producten/:id/foto`
- `GET /api/productrollen`
- `POST /api/leveranciercontacten`
- `POST /api/leveranciers`
- `POST /api/prijsregels`
- `POST /api/producten/:id/prijs`
- `POST /api/productrollen`
- `PUT /api/leveranciercontacten/:id`

## `regels/routes.mjs`

- `GET /api/regels`
- `POST /api/regels`

## `reiskosten.mjs`

- `GET /api/projectreiskosten/:id`
- `GET /api/projectreiskosten/:id/overzicht`
- `POST /api/projectreiskosten/:id/gepland`
- `POST /api/projectreiskosten/:id/gepland-weg`
- `PUT /api/projectreiskosten/:id`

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
- `POST /api/amexkoppel`
- `POST /api/ritdoorbelasting`
- `POST /api/ritexport`
- `POST /api/ritexport/:id/verwerkt`
- `POST /api/rittarieven`
- `POST /api/ritten/:id/correctie`
- `PUT /api/ritten/:id`

## `sales.mjs`

- `DELETE /api/offertelessen/:id`
- `DELETE /api/offertetekeningen/:id`
- `GET /api/conceptoffertes/:id/pdf`
- `GET /api/offertelessen`
- `GET /api/offertes/:id/html`
- `GET /api/offertetekeningen/:id`
- `POST /api/offertelessen`
- `POST /api/offertes/:id/bewerkbaar`
- `POST /api/offertes/:id/koppeling`
- `POST /api/offertes/:id/mailconcept`
- `POST /api/offertes/:id/mailcontrole`
- `POST /api/offertes/:id/review`
- `POST /api/offertes/:id/schema`
- `POST /api/offertes/:id/status`
- `POST /api/offertewizard`

## `salesapp/routes.mjs`

- `GET /api/salesapp`
- `POST /api/salesappdeal`

## `salesdb/kansen.mjs`

- `GET /api/kansklanten`
- `POST /api/kansen/:id/actie`
- `POST /api/kansen/:id/contact`
- `POST /api/kansen/:id/notitie`

## `scherm/routes.mjs`

- `GET /api/gespreknotities`
- `POST /api/gespreknotities`

## `scope/scope.mjs`

- `GET /api/projectscope/:id`

## `strategie/routes.mjs`

- `PUT /api/strategie/:id`

## `triage/routes.mjs`

- `GET /api/triage`

## `vandaag/doorzet.mjs`

- `POST /api/doorzetten`

## `verbouwing/routes.mjs`

- `GET /api/verbouwing`
- `POST /api/verbouwing`

## `verlof/routes.mjs`

- `POST /api/verlof/:id`

## `voortgang/routes.mjs`

- `GET /api/voortgang/:id`
- `POST /api/voortgang/:id/bijwerken`
- `POST /api/voortgang/:id/status`
- `PUT /api/voortgang/:id/bron`

## `vraagdzt/vraag.mjs`

- `GET /api/vraagdztboom`
- `GET /api/vraagdztregels`
- `GET /api/werk/:id/weten`

## `webaanvraag/aanvraag.mjs`

- `POST /api/webaanvraag`

## `webofferte/link.mjs`

- `POST /api/offertelinks/:id/intrek`
- `POST /api/offertes/:id/links`

## `webofferte/webofferte.mjs`

- `POST /api/offertes/:id/meekijker`
- `POST /api/offertes/:id/webantwoord`

## `werk/overleg.mjs`

- `GET /api/werkoverdracht`
- `GET /api/werkupdates`
- `POST /api/werkoverdracht`
- `POST /api/werkoverdracht/:id/keuze`
- `POST /api/werkupdate/:id/antwoord`
- `PUT /api/werkoverdracht/:id`

## `werk/projectauto.mjs`

- `POST /api/projectauto/:id`

## `werk/projectdoc.mjs`

- `DELETE /api/projectdocfoto/:id`
- `DELETE /api/projectdockabel/:id`
- `DELETE /api/projectdoctekening/:id`
- `GET /api/projectdoc/:id/verbindingen`
- `GET /api/projectdocfoto/:id`
- `GET /api/projectdockabellijst/:id`
- `GET /api/projectdockabels/:id`
- `GET /api/projectdocpunt/:id/geschiedenis`
- `GET /api/projectdocrij/:id/geschiedenis`
- `GET /api/projectdocrij/:id/storingen`
- `GET /api/projectdocschema/:id`
- `GET /api/projectdoctekening/:id`
- `POST /api/projectdoc/:id/sessieeinde`
- `POST /api/projectdocgevonden/:id`
- `POST /api/projectdockabels/:id`
- `POST /api/projectdocmelding/:id`
- `POST /api/projectdocrij/:id/verbind`
- `POST /api/projectdocrij/:id/vervang`
- `POST /api/projectdocrij/:id/voorklant`
- `PUT /api/projectdockabel/:id`
- `PUT /api/projectdockabels/:id`
- `PUT /api/projectdoctekening/:id`

## `werk/projecten.mjs`

- `GET /api/projectstappen/:id/foto`
- `GET /api/projectstappen/:id/kennis`
- `GET /api/projectstappen/:id/uren`
- `GET /api/projecttemplates`
- `POST /api/projectstappen/:id/af`
- `POST /api/projectstappen/:id/escaleer`
- `POST /api/projectvoorstellen/:id`
- `POST /api/werkprojecten/:id/aanvulling`
- `POST /api/werkprojecten/:id/afronden`
- `POST /api/werkprojecten/:id/fases`
- `POST /api/werkprojecten/:id/fasestand`
- `POST /api/werkprojecten/:id/klantdocumentweg`
- `POST /api/werkprojecten/:id/klantdocumentzicht`
- `POST /api/werkprojecten/:id/kolom`
- `POST /api/werkprojecten/:id/partner`
- `POST /api/werkprojecten/:id/samenvoegen`
- `POST /api/werkprojecten/:id/soort`
- `POST /api/werkprojecten/:id/template`
- `POST /api/werkprojecten/:id/vantemplate`

## `werk/projectlog.mjs`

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

- `GET /api/werk/:id/bijlage`
- `GET /api/werk/:id/foto`
- `GET /api/werkcijfers`
- `GET /api/werkdev`
- `GET /api/werklabels`
- `GET /api/werkterugkerend`
- `POST /api/werk/:id/contact`
- `POST /api/werk/:id/heropen`
- `POST /api/werk/:id/sluit`
- `POST /api/werk/:id/stagepool`
- `POST /api/werk/:id/timer`
- `POST /api/werk/:id/uitleg`
- `POST /api/werkbulk`
- `POST /api/werklabels`
- `POST /api/werkterugkerend`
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

## `wispr/lezer.mjs`

- `GET /api/wisprkoppel`
- `GET /api/wisprterug`
