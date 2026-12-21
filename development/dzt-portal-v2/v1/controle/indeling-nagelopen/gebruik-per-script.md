# Indeling nagelopen: gebruik per script in `scripts/`

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). **Nagelopen door:** Claude, 21 december 2026, op verzoek van Losseny (*"loop de 157 meldingen over de indeling na"*). Overzicht: [indeling-nagelopen.md](indeling-nagelopen.md).

Gemaakt met `scripts/gebruik.py --scripts`.

## `scripts/ai-meting.mjs`

- Staat nu bij: **uitrol-en-bewaking** (42 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `scripts/codex.mjs`

- Staat nu bij: **uitrol-en-bewaking** (106 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **samenwerking** (1): `codex/publicatie.mjs`; **server** (1): `db.mjs`

## `scripts/concept-meting.mjs`

- Staat nu bij: **uitrol-en-bewaking** (18 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`

## `scripts/deel.mjs`

- Staat nu bij: **uitrol-en-bewaking** (31 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`

## `scripts/droogloop-offertewijziging.mjs`

- Staat nu bij: **uitrol-en-bewaking** (38 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **mail-weging-en-concepten** (1): `mail/acties.mjs`; **mail-naar-werk** (1): `mail/offertewijziging.mjs`

## `scripts/eigenaar-slot.mjs`

- Staat nu bij: **uitrol-en-bewaking** (29 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **identiteit** (1): `eigenaarslot/slot.mjs`

## `scripts/fit.mjs`

- Staat nu bij: **uitrol-en-bewaking** (41 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `hulp.mjs`

## `scripts/groei.mjs`

- Staat nu bij: **uitrol-en-bewaking** (155 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **prive** (4): `groei/leerlijnen.mjs`, `groei/leren.mjs`, `groei/rapport.mjs`, `groei/route.mjs`; **vandaag-en-dag** (1): `agenda.mjs`; **server** (1): `db.mjs`

## `scripts/harvest-afkoppelen.mjs`

- Staat nu bij: **uitrol-en-bewaking** (54 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **harvest-en-overstap** (1): `harvest.mjs`

## `scripts/harvest-betaald.mjs`

- Staat nu bij: **uitrol-en-bewaking** (24 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `server.mjs`; **facturen** (1): `facturen.mjs`

## `scripts/hr-plusmin.mjs`

- Staat nu bij: **uitrol-en-bewaking** (33 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `scripts/hr-vul.mjs`

- Staat nu bij: **uitrol-en-bewaking** (38 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `scripts/idee.mjs`

- Staat nu bij: **uitrol-en-bewaking** (54 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **verslag-en-opnames** (3): `idee/kern.mjs`, `idee/routes.mjs`, `idee/spraak.mjs`; **geheimen-en-koppelingen** (2): `drive.mjs`, `geheimen.mjs`; **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`

## `scripts/inkoop.mjs`

- Staat nu bij: **uitrol-en-bewaking** (20 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **inkoop** (1): `inkoop/inkoop.mjs`

## `scripts/intake-droogloop.mjs`

- Staat nu bij: **uitrol-en-bewaking** (108 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (3): `db.mjs`, `hulp.mjs`, `server.mjs`; **service** (2): `werk/storing.mjs`, `werk/support.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **klanten** (1): `klanten/routes.mjs`

## `scripts/kantoor-bericht.mjs`

- Staat nu bij: **uitrol-en-bewaking** (18 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **kantoor-motor** (1): `kantoor/kern.mjs`

## `scripts/kantoor-leads.mjs`

- Staat nu bij: **uitrol-en-bewaking** (58 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **kantoor-motor** (1): `kantoor/leads.mjs`

## `scripts/kantoor.mjs`

- Staat nu bij: **uitrol-en-bewaking** (57 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `server.mjs`; **kantoor-motor** (1): `kantoor/tips.mjs`

## `scripts/ketens.mjs`

- Staat nu bij: **uitrol-en-bewaking** (46 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **regels-en-ketens** (3): `ketens/ketens-db.mjs`, `ketens/mailsync.mjs`, `ketens/routes.mjs`; **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/klantmail.mjs`

- Staat nu bij: **uitrol-en-bewaking** (53 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **klantportaal** (2): `klantportaal/klantmail.mjs`, `klantportaal/smtp.mjs`; **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/learning.mjs`

- Staat nu bij: **uitrol-en-bewaking** (147 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **learning** (4): `learning/push.mjs`, `learning/route.mjs`, `learning/stof.mjs`, `leren/motor.mjs`; **server** (1): `db.mjs`

## `scripts/licentie-import.mjs`

- Staat nu bij: **uitrol-en-bewaking** (79 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `hulp.mjs`

## `scripts/locatie.mjs`

- Staat nu bij: **uitrol-en-bewaking** (49 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`

## `scripts/mail-tekstherstel.mjs`

- Staat nu bij: **uitrol-en-bewaking** (89 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: **mail-kern** (1): `mail/toets.mjs`
- Gebruikt zelf: **mail-kern** (3): `mail/gmail-dienst.mjs`, `mail/gmail/client.mjs`, `mail/gmail/normalize.mjs`; **server** (2): `db.mjs`, `hulp.mjs`; **vandaag-en-dag** (1): `dag/routes.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/mail.mjs`

- Staat nu bij: **uitrol-en-bewaking** (207 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **mail-kern** (2): `gmail.mjs`, `mail/verzonden.mjs`; **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **mail-weging-en-concepten** (1): `mail/acties.mjs`; **achtergrond-en-ai** (1): `push.mjs`

## `scripts/marketing.mjs`

- Staat nu bij: **uitrol-en-bewaking** (26 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **mail-naar-werk** (1): `mail/notion-todo.mjs`; **marketing-en-content** (1): `marketing/import.mjs`

## `scripts/meldingen.mjs`

- Staat nu bij: **uitrol-en-bewaking** (61 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/neryx-box.mjs`

- Staat nu bij: **uitrol-en-bewaking** (45 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`

## `scripts/offerte-versie-samenvoegen.mjs`

- Staat nu bij: **uitrol-en-bewaking** (45 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (2): `db.mjs`, `hulp.mjs`

## `scripts/oplevering.mjs`

- Staat nu bij: **uitrol-en-bewaking** (21 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`

## `scripts/opruimen.mjs`

- Staat nu bij: **uitrol-en-bewaking** (79 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `scripts/opvolgen.mjs`

- Staat nu bij: **uitrol-en-bewaking** (15 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/proef.mjs`

- Staat nu bij: **uitrol-en-bewaking** (973 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **vandaag-en-dag** (2): `agenda.mjs`, `meldingen/bundel.mjs`; **server** (2): `db.mjs`, `server.mjs`; **prive** (2): `fit/opslag.mjs`, `fit/proefplan.mjs`; **learning** (2): `learning/extra.mjs`, `learning/route.mjs`; **care** (1): `care/rapport.mjs`; **geheimen-en-koppelingen** (1): `koppeling.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`; **achtergrond-en-ai** (1): `push.mjs`; **toetsen-en-poorten** (1): `toetsdb.mjs`

## `scripts/rinkel.mjs`

- Staat nu bij: **uitrol-en-bewaking** (33 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`

## `scripts/sales-import.mjs`

- Staat nu bij: **uitrol-en-bewaking** (43 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **kansen** (2): `salesdb/import.mjs`, `salesdb/kern.mjs`; **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **mail-naar-werk** (1): `mail/notion-todo.mjs`

## `scripts/salesapp.mjs`

- Staat nu bij: **uitrol-en-bewaking** (17 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`

## `scripts/sleutel-mcp.mjs`

- Staat nu bij: **uitrol-en-bewaking** (14 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/stemnotitie.mjs`

- Staat nu bij: **uitrol-en-bewaking** (35 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `locatie/kern.mjs`

## `scripts/strategie.mjs`

- Staat nu bij: **uitrol-en-bewaking** (69 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: **prive** (1): `strategie/toets.mjs`
- Gebruikt zelf: **server** (1): `db.mjs`; **prive** (1): `strategie/kern.mjs`

## `scripts/taak-uren.ps1`

- Staat nu bij: **uitrol-en-bewaking** (68 regels)
- Gebruikt door: **server** (1): `package.json`; **uitrol-en-bewaking** (1): `wachter.mjs`
- Gebruikt door toetsen: geen
- Gebruikt zelf: geen

## `scripts/triage.mjs`

- Staat nu bij: **uitrol-en-bewaking** (36 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **service** (2): `triage/ronde.mjs`, `triage/triagezeef.mjs`; **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`

## `scripts/uren.mjs`

- Staat nu bij: **uitrol-en-bewaking** (79 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`

## `scripts/verbouwing.mjs`

- Staat nu bij: **uitrol-en-bewaking** (12 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`

## `scripts/vraag.mjs`

- Staat nu bij: **uitrol-en-bewaking** (15 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`

## `scripts/webaanvraag.mjs`

- Staat nu bij: **uitrol-en-bewaking** (48 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **kansen** (1): `webaanvraag/aanvraag.mjs`

## `scripts/werk.mjs`

- Staat nu bij: **uitrol-en-bewaking** (200 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **service** (3): `werk/kern.mjs`, `werk/spiegel.mjs`, `werk/storing.mjs`; **server** (2): `db.mjs`, `server.mjs`; **geheimen-en-koppelingen** (1): `geheimen.mjs`; **mail-naar-werk** (1): `mail/notion-todo.mjs`; **projecten** (1): `werk/projecttaken.mjs`

## `scripts/werknemers.mjs`

- Staat nu bij: **uitrol-en-bewaking** (38 regels)
- Gebruikt door: geen
- Gebruikt door toetsen: geen
- Gebruikt zelf: **server** (1): `db.mjs`; **werknemers-en-locatie** (1): `werknemers/kern.mjs`
