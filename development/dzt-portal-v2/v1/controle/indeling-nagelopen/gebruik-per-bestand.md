# Indeling nagelopen: gebruik per gemeld bestand

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

Gemaakt met `scripts/gebruik.py`. "Gebruikt door" en "Gebruikt zelf" komen uit de `import`-regels met een relatief pad; voor een bestand dat geen `.mjs` is ook uit de bestandsnaam als tekst in een ander bestand. Het getal is het aantal bestanden.

## `voorstel-toets.mjs`

- Staat nu bij: **offertes** (229 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `server.mjs`; **kantoor-motor** (1): `kantoor/motor.mjs`; **mail-weging-en-concepten** (1): `mail/concepten-ai.mjs`; **mail-kern** (1): `mailweergave.js`; **assistent-en-gesprek** (1): `mcp-tools.mjs`; **toetsen-en-poorten** (1): `toetsdb.mjs`

## `werklijst-toets.mjs`

- Staat nu bij: **command** (345 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: **toetsen-en-poorten** (1): `toets.mjs`
- Gebruikt zelf: **mail-kern** (1): `mailweergave.js`

## `jedag.js`

- Staat nu bij: **command** (855 regels)
- Gebruikt door: **command** (3): `app.js`, `index.html`, `sw.js`; **vandaag-en-dag** (2): `vandaag/moment.mjs`, `vandaag/open.mjs`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **vandaag-en-dag** (2): `vandaag/toets-moment.mjs`, `vandaag/toets.mjs`; **toetsen-en-poorten** (1): `toets.mjs`
- Gebruikt zelf: geen

## `foto_verklein.py`

- Staat nu bij: **notities** (36 regels)
- Gebruikt door: **offertes** (1): `producten.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `manifest.json`

- Staat nu bij: **schil** (31 regels)
- Gebruikt door: **command** (2): `index.html`, `sw.js`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **toetsen-en-poorten** (1): `toets.mjs`
- Gebruikt zelf: geen

## `sleutel-harvest.mjs`

- Staat nu bij: **geheimen-en-koppelingen** (27 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `sleutel-openai.mjs`

- Staat nu bij: **geheimen-en-koppelingen** (17 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `gmail.mjs`

- Staat nu bij: **mail-kern** (295 regels)
- Gebruikt door: **facturen** (1): `facturen.mjs`; **project-uitvoering** (1): `licentie/licentie.mjs`; **mail-weging-en-concepten** (1): `mail/stapel.mjs`; **offertes** (1): `sales.mjs`; **uitrol-en-bewaking** (1): `scripts/mail.mjs`; **server** (1): `server.mjs`; **service** (1): `werk/support.mjs`
- Gebruikt door toetsen: **care** (1): `care/toets.mjs`; **mail-kern** (1): `mail/toets.mjs`; **kansen** (1): `opvolgen/toets.mjs`; **toetsen-en-poorten** (1): `toets.mjs`
- Gebruikt zelf: **mail-weging-en-concepten** (3): `handtekening.mjs`, `mail/adrescheck.mjs`, `mail/concepten.mjs`; **geheimen-en-koppelingen** (2): `drive.mjs`, `geheimen.mjs`; **vandaag-en-dag** (1): `agenda.mjs`; **care** (1): `care/onboardingmail.mjs`; **mail-kern** (1): `mail/gmail/normalize.mjs`

## `geld.mjs`

- Staat nu bij: **facturen** (92 regels)
- Gebruikt door: **facturen** (2): `facturen.mjs`, `factuur_pdf.mjs`; **prive** (2): `financien/kern.mjs`, `financien/routes.mjs`; **offertes** (2): `sales.mjs`, `termijnen.mjs`; **declaraties** (1): `declaraties/bundel.mjs`; **harvest-en-overstap** (1): `harvest.mjs`; **payroll** (1): `payroll/payroll.mjs`; **vandaag-en-dag** (1): `vandaag/open.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `factuur_pdf.mjs`

- Staat nu bij: **facturen** (150 regels)
- Gebruikt door: **project-uitvoering** (3): `oplevering/oplevering.mjs`, `pakbon/pakbon.mjs`, `voortgang/routes.mjs`; **projecten** (3): `werk/engineering.mjs`, `werk/meetingrapport.mjs`, `werk/projectnotitie.mjs`; **klantportaal** (2): `klantportaal/proef.mjs`, `klantportaal/routes.mjs`; **learning** (2): `learning/routes.mjs`, `learning/stage.mjs`; **verslag-en-opnames** (2): `verslag/verslag.mjs`, `verslag/webversie.mjs`; **project-documenten** (2): `werk/projectdoc-rapport.mjs`, `werk/projectdoc.mjs`; **care** (1): `care/rapport.mjs`; **facturen** (1): `facturen.mjs`; **schil** (1): `huisstijl/routes.mjs`; **orders-en-po** (1): `inkooporder/inkooporder.mjs`; **klanten** (1): `klanten/team.mjs`; **payroll** (1): `payroll/payroll.mjs`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **schil** (1): `huisstijl/toets.mjs`; **toetsen-en-poorten** (1): `toets.mjs`
- Gebruikt zelf: **facturen** (1): `geld.mjs`

## `kantoor/feedback-werk.mjs`

- Staat nu bij: **kantoor-hulp** (57 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **kantoor-hulp** (1): `kantoor/feedback-claude.mjs`

## `kantoor/leveranciers.mjs`

- Staat nu bij: **kantoor-motor** (29 regels)
- Gebruikt door: **orders-en-po** (3): `orders/inkoopstatus.mjs`, `orders/inkooptaken.mjs`, `po/po.mjs`; **kantoor-hulp** (2): `kantoor/dossier.mjs`, `kantoor/prijsaanvraag.mjs`; **schil** (1): `huisstijl/routes.mjs`; **klanten** (1): `klanten/nieuw.mjs`; **mail-kern** (1): `mail/regeltabel.mjs`; **project-uitvoering** (1): `ontvangst/ontvangst.mjs`; **offertes** (1): `producten.mjs`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **toetsen-en-poorten** (1): `toets.mjs`
- Gebruikt zelf: geen

## `kantoor/vraag.mjs`

- Staat nu bij: **kantoor-motor** (190 regels)
- Gebruikt door: **server** (1): `server.mjs`
- Gebruikt door toetsen: **kantoor-motor** (1): `kantoor/toets-vraag.mjs`
- Gebruikt zelf: **learning** (4): `learning/dagplan.mjs`, `learning/route.mjs`, `learning/stof.mjs`, `leren/motor.mjs`; **kantoor-motor** (2): `kantoor/motor.mjs`, `kantoor/zoekvraag.mjs`; **prive** (1): `fit/routes.mjs`; **server** (1): `hulp.mjs`

## `kantoor/dzt-voor-het-team.md`

- Staat nu bij: **kantoor-motor** (37 regels)
- Gebruikt door: **kantoor-motor** (1): `kantoor/vraag.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `kantoor/linear.mjs`

- Staat nu bij: **kantoor-motor** (248 regels)
- Gebruikt door: **service** (2): `klus/templates.mjs`, `werk/lezers.mjs`; **vandaag-en-dag** (2): `vandaag/doorzet.mjs`, `vandaag/open.mjs`; **kantoor-motor** (1): `kantoor/motor.mjs`; **mail-naar-werk** (1): `mail/notion-todo.mjs`; **projecten** (1): `werk/projecten.mjs`
- Gebruikt door toetsen: **service** (2): `werk/toets-lezers.mjs`, `werk/toets.mjs`; **kantoor-motor** (1): `kantoor/toets.mjs`
- Gebruikt zelf: **server** (1): `hulp.mjs`; **kantoor-motor** (1): `kantoor/kern.mjs`; **service** (1): `werk/lezers.mjs`

## `kantoor/dashboardkeuze.mjs`

- Staat nu bij: **kantoor-hulp** (68 regels)
- Gebruikt door: **server** (1): `server.mjs`
- Gebruikt door toetsen: **kantoor-hulp** (1): `kantoor/toets-dashboardkeuze.mjs`
- Gebruikt zelf: **prive** (1): `fit/routes.mjs`; **server** (1): `hulp.mjs`; **learning** (1): `learning/stof.mjs`

## `klanten/inkoop.mjs`

- Staat nu bij: **klanten** (134 regels)
- Gebruikt door: **orders-en-po** (3): `inkooporder/inkooporder.mjs`, `orders/inkoopstatus.mjs`, `orders/orders.mjs`; **klanten** (1): `klanten/routes.mjs`; **project-uitvoering** (1): `ontvangst/ontvangst.mjs`; **assistent-en-gesprek** (1): `scherm/routes.mjs`
- Gebruikt door toetsen: **klanten** (1): `klanten/toets.mjs`; **orders-en-po** (1): `orders/toets.mjs`
- Gebruikt zelf: **mail-weging-en-concepten** (1): `mail/stil.mjs`; **service** (1): `werk/lezers.mjs`

## `klantportaal/smtp.mjs`

- Staat nu bij: **klantportaal** (122 regels)
- Gebruikt door: **uitrol-en-bewaking** (2): `scripts/klantmail.mjs`, `wachter.mjs`; **server** (1): `server.mjs`; **service** (1): `werk/escalatie.mjs`
- Gebruikt door toetsen: **inkoop** (1): `inkoop/toets.mjs`; **klantportaal** (1): `klantportaal/toets-klantmail.mjs`
- Gebruikt zelf: geen

## `klantportaal/webauthn.mjs`

- Staat nu bij: **klantportaal** (114 regels)
- Gebruikt door: **identiteit** (1): `eigenaarslot/slot.mjs`; **klantportaal** (1): `klantportaal/login.mjs`
- Gebruikt door toetsen: **identiteit** (1): `eigenaarslot/toets.mjs`; **klantportaal** (1): `klantportaal/toets-webauthn.mjs`
- Gebruikt zelf: geen

## `learning/stof.mjs`

- Staat nu bij: **learning** (564 regels)
- Gebruikt door: **learning** (4): `learning/kennis-aanpassen.mjs`, `learning/kennis.mjs`, `learning/push.mjs`, `learning/routes.mjs`; **kantoor-hulp** (2): `kantoor/dashboardkeuze.mjs`, `kantoor/feedback.mjs`; **hr-en-offboarding** (1): `hr/cijfers.mjs`; **kantoor-motor** (1): `kantoor/vraag.mjs`; **samenwerking** (1): `releases/releases.mjs`; **uitrol-en-bewaking** (1): `scripts/learning.mjs`; **server** (1): `server.mjs`; **profiel-en-team** (1): `team/jedag.mjs`; **uren** (1): `urenapp/routes.mjs`
- Gebruikt door toetsen: **service** (2): `werk/toets-stagepool.mjs`, `werk/toets.mjs`; **learning** (1): `learning/toets.mjs`
- Gebruikt zelf: **learning** (2): `learning/route.mjs`, `leren/motor.mjs`; **kantoor-motor** (1): `kantoor/motor.mjs`; **mail-weging-en-concepten** (1): `mail/weging.mjs`

## `mail/cc-dagzin.js`

- Staat nu bij: **mail-kern** (1362 regels)
- Gebruikt door: **mail-weging-en-concepten** (1): `mail/acties.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: **mail-kern** (1): `mail/cc-datum.js`

## `mail/offertewijziging.mjs`

- Staat nu bij: **mail-naar-werk** (257 regels)
- Gebruikt door: **kantoor-motor** (1): `kantoor/motor.mjs`; **mail-weging-en-concepten** (1): `mail/acties.mjs`; **mail-naar-werk** (1): `mail/notion-todo.mjs`; **uitrol-en-bewaking** (1): `scripts/droogloop-offertewijziging.mjs`
- Gebruikt door toetsen: **kantoor-hulp** (1): `kantoor/toets-prijsaanvraag.mjs`
- Gebruikt zelf: **mail-weging-en-concepten** (3): `mail/concepten-ai.mjs`, `mail/concepten.mjs`, `mail/weging.mjs`; **kantoor-hulp** (2): `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`

## `mail/notion-todo.mjs`

- Staat nu bij: **mail-naar-werk** (420 regels)
- Gebruikt door: **uitrol-en-bewaking** (3): `scripts/marketing.mjs`, `scripts/sales-import.mjs`, `scripts/werk.mjs`; **mail-kern** (2): `mail/routes.mjs`, `mail/werklijst.mjs`; **notities** (2): `notitie-ai.mjs`, `notitie-dossier.mjs`; **vandaag-en-dag** (2): `vandaag/doorzet.mjs`, `vandaag/todo.mjs`; **inkoop** (1): `inkoop/exact.mjs`; **kantoor-motor** (1): `kantoor/tips.mjs`; **regels-en-ketens** (1): `ketens/mailsync.mjs`; **mail-naar-werk** (1): `mail/todo-db.mjs`; **orders-en-po** (1): `po/po.mjs`; **ritten-en-reiskosten** (1): `reiskosten.mjs`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **kantoor-hulp** (1): `kantoor/toets-prijsaanvraag.mjs`; **kantoor-motor** (1): `kantoor/toets-tips.mjs`; **mail-naar-werk** (1): `mail/toets-todo-db.mjs`; **mail-kern** (1): `mail/toets.mjs`; **assistent-en-gesprek** (1): `scherm/toets.mjs`
- Gebruikt zelf: **mail-weging-en-concepten** (3): `mail/acties.mjs`, `mail/concepten-ai.mjs`, `mail/concepten.mjs`; **service** (2): `werk/routes.mjs`, `werk/spiegel.mjs`; **server** (1): `hulp.mjs`; **kantoor-motor** (1): `kantoor/linear.mjs`; **mail-kern** (1): `mail/gmail-dienst.mjs`; **mail-naar-werk** (1): `mail/offertewijziging.mjs`; **achtergrond-en-ai** (1): `push.mjs`

## `mail/planblok.mjs`

- Staat nu bij: **mail-naar-werk** (575 regels)
- Gebruikt door: **vandaag-en-dag** (3): `agenda.mjs`, `vandaag/moment.mjs`, `vandaag/open.mjs`; **hr-en-offboarding** (2): `hr/cijfers.mjs`, `offboarding/routes.mjs`; **mail-kern** (2): `mail/routes.mjs`, `mail/werklijst.mjs`; **bank-en-amex** (1): `amex/fleurmail.mjs`; **beveiliging** (1): `beveiliging/melding.mjs`; **profiel-en-team** (1): `kantoorscherm/aanwezig.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`; **mail-weging-en-concepten** (1): `mail/stil.mjs`; **ritten-en-reiskosten** (1): `reiskosten.mjs`; **server** (1): `server.mjs`; **uren** (1): `urenapp/herinnering.mjs`; **verlof** (1): `verlof/routes.mjs`; **service** (1): `werk/escalatie.mjs`
- Gebruikt door toetsen: **mail-kern** (1): `mail/toets.mjs`; **uren** (1): `urenapp/toets.mjs`
- Gebruikt zelf: **vandaag-en-dag** (3): `agenda.mjs`, `vandaag/moment.mjs`, `vandaag/todo.mjs`; **mail-kern** (2): `mail/domain.mjs`, `mail/mail-visibility.mjs`; **mail-weging-en-concepten** (1): `mail/acties.mjs`; **uren** (1): `uren.mjs`; **ritten-en-reiskosten** (1): `vertrekadres.mjs`

## `mail/stil.mjs`

- Staat nu bij: **mail-weging-en-concepten** (198 regels)
- Gebruikt door: **hr-en-offboarding** (2): `hr/cijfers.mjs`, `offboarding/kern.mjs`; **klanten** (1): `klanten/inkoop.mjs`; **mail-kern** (1): `mail/werklijst.mjs`; **orders-en-po** (1): `orders/orders.mjs`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **mail-kern** (1): `mail/toets.mjs`
- Gebruikt zelf: **server** (1): `hulp.mjs`; **mail-weging-en-concepten** (1): `mail/acties.mjs`; **mail-kern** (1): `mail/mail-visibility.mjs`; **mail-naar-werk** (1): `mail/planblok.mjs`; **achtergrond-en-ai** (1): `push.mjs`; **vandaag-en-dag** (1): `vandaag/wie.mjs`

## `mail/weging.mjs`

- Staat nu bij: **mail-weging-en-concepten** (524 regels)
- Gebruikt door: **vandaag-en-dag** (4): `dag/voorbereiding.mjs`, `vandaag/context.mjs`, `vandaag/overzicht.mjs`, `vandaag/wie.mjs`; **mail-weging-en-concepten** (4): `mail/concepten-ai.mjs`, `mail/samenvatting.mjs`, `mail/stapel.mjs`, `mail/wachten.mjs`; **mail-naar-werk** (3): `mail/mailronde.mjs`, `mail/offertewijziging.mjs`, `mail/projectvoorstel.mjs`; **prive** (2): `groei/leren.mjs`, `groei/rapport.mjs`; **kantoor-motor** (2): `kantoor/bronnen.mjs`, `kantoor/tips.mjs`; **kantoor-hulp** (2): `kantoor/offerte-binnen.mjs`, `kantoor/prijsaanvraag.mjs`; **service** (2): `werk/routes.mjs`, `werk/troubleshoot.mjs`; **learning** (1): `learning/stof.mjs`; **mail-kern** (1): `mail/werklijst.mjs`; **kansen** (1): `salesapp/routes.mjs`; **server** (1): `server.mjs`; **projecten** (1): `werk/projecten.mjs`
- Gebruikt door toetsen: **mail-kern** (1): `mail/toets.mjs`; **verslag-en-opnames** (1): `stemnotitie/toets.mjs`; **service** (1): `werk/toets-a.mjs`
- Gebruikt zelf: **achtergrond-en-ai** (3): `achtergrond.mjs`, `ai-route.mjs`, `privacyfilter.mjs`; **mail-kern** (3): `mail/regels.mjs`, `mail/regeltabel.mjs`, `mailweergave.js`; **vandaag-en-dag** (1): `dag/reis.mjs`; **server** (1): `hulp.mjs`; **mail-weging-en-concepten** (1): `mail/acties.mjs`

## `po/pdftekst.py`

- Staat nu bij: **orders-en-po** (21 regels)
- Gebruikt door: **inkoop** (1): `inkoop/pdf.mjs`; **project-uitvoering** (1): `licentie/licentie.mjs`; **orders-en-po** (1): `po/po.mjs`
- Gebruikt door toetsen: **orders-en-po** (1): `po/toets.mjs`
- Gebruikt zelf: geen

## `urenmcp/kenniszoek.mjs`

- Staat nu bij: **uren-mcp** (184 regels)
- Gebruikt door: **uren-mcp** (1): `urenmcp/mcp.mjs`
- Gebruikt door toetsen: **learning** (1): `learning/toets.mjs`; **uren-mcp** (1): `urenmcp/toets-kenniszoek.mjs`
- Gebruikt zelf: geen

## `vandaag/takenlijst.mjs`

- Staat nu bij: **vandaag-en-dag** (116 regels)
- Gebruikt door: **server** (1): `server.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `hulp.mjs`; **assistent-en-gesprek** (1): `scherm/kern.mjs`

## `vandaag/tekst.html`

- Staat nu bij: **vandaag-en-dag** (33 regels)
- Gebruikt door: **server** (1): `server.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `vandaag/tekst.js`

- Staat nu bij: **vandaag-en-dag** (74 regels)
- Gebruikt door: **server** (1): `server.mjs`; **vandaag-en-dag** (1): `vandaag/tekst.html`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `vandaag/doorzet.mjs`

- Staat nu bij: **vandaag-en-dag** (130 regels)
- Gebruikt door: **server** (1): `server.mjs`
- Gebruikt door toetsen: **vandaag-en-dag** (1): `vandaag/toets.mjs`
- Gebruikt zelf: **kantoor-motor** (2): `kantoor/kern.mjs`, `kantoor/linear.mjs`; **service** (2): `werk/routes.mjs`, `werk/spiegel.mjs`; **vandaag-en-dag** (1): `agenda.mjs`; **server** (1): `hulp.mjs`; **regels-en-ketens** (1): `ketens/schrijf.mjs`; **mail-naar-werk** (1): `mail/notion-todo.mjs`; **notities** (1): `notities.mjs`

## `werk/engineering.mjs`

- Staat nu bij: **projecten** (454 regels)
- Gebruikt door: **project-uitvoering** (2): `scope/scope.mjs`, `voortgang/routes.mjs`; **project-documenten** (1): `werk/projectdoc.mjs`
- Gebruikt door toetsen: **project-uitvoering** (1): `voortgang/toets.mjs`; **project-documenten** (1): `werk/toets-projectdoc.mjs`
- Gebruikt zelf: **facturen** (1): `factuur_pdf.mjs`; **server** (1): `hulp.mjs`

## `werk/aanvulling.mjs`

- Staat nu bij: **service** (158 regels)
- Gebruikt door: **service** (3): `werk/routes.mjs`, `werk/troubleshoot.mjs`, `werk/uitleg.mjs`; **projecten** (1): `werk/projecten.mjs`
- Gebruikt door toetsen: **service** (2): `werk/toets-template.mjs`, `werk/toets.mjs`
- Gebruikt zelf: **kantoor-motor** (1): `kantoor/zoekvraag.mjs`

## `werk/dubbel.mjs`

- Staat nu bij: **service** (116 regels)
- Gebruikt door: **klanten** (2): `klanten/nieuw.mjs`, `klanten/routes.mjs`; **offertes** (1): `sales.mjs`; **server** (1): `server.mjs`; **projecten** (1): `werk/projecten.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `hulp.mjs`

## `werk/partner.mjs`

- Staat nu bij: **service** (18 regels)
- Gebruikt door: **projecten** (2): `werk/projecten.mjs`, `werk/projectnotitie.mjs`; **project-uitvoering** (1): `oplevering/oplevering.mjs`; **project-documenten** (1): `werk/projectdoc.mjs`; **service** (1): `werk/routes.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `werk/overleg.mjs`

- Staat nu bij: **projecten** (274 regels)
- Gebruikt door: **server** (1): `server.mjs`; **service** (1): `werk/routes.mjs`
- Gebruikt door toetsen: **service** (1): `werk/toets-service.mjs`
- Gebruikt zelf: **service** (3): `werk/kern.mjs`, `werk/routes.mjs`, `werk/spiegel.mjs`; **server** (1): `hulp.mjs`

## `werk/toets-template.mjs`

- Staat nu bij: **service** (67 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **service** (2): `klus/templates.mjs`, `werk/aanvulling.mjs`; **server** (1): `db.mjs`; **toetsen-en-poorten** (1): `toetsdb.mjs`; **projecten** (1): `werk/projecten.mjs`

## `werk/toets-partner.mjs`

- Staat nu bij: **service** (217 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `server.mjs`; **toetsen-en-poorten** (1): `toetsdb.mjs`

## `werk/toets-klantoverzicht.mjs`

- Staat nu bij: **service** (30 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `werk/werk.webmanifest`

- Staat nu bij: **service** (21 regels)
- Gebruikt door: **werk-scherm** (3): `werk/scherm.js`, `werk/sw.js`, `werk/werk.html`; **server** (1): `server.mjs`
- Gebruikt door toetsen: **service** (2): `werk/toets-partner.mjs`, `werk/toets.mjs`; **home** (1): `portaal/toets.mjs`; **werk-scherm** (1): `werk/toets-offline.mjs`
- Gebruikt zelf: geen

## `care/rapport.css`

- Staat nu bij: **care** (201 regels)
- Gebruikt door: **schil** (3): `huisstijl/bron.json`, `huisstijl/document.mjs`, `huisstijl/routes.mjs`; **care** (1): `care/rapport.mjs`; **project-documenten** (1): `werk/projectdoc-rapport.mjs`
- Gebruikt door toetsen: **schil** (1): `huisstijl/toets.mjs`
- Gebruikt zelf: geen
