# Mail naar werk: open vragen en niet onderzocht

**Module:** [Mail naar werk](mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Voor Dennie of Losseny**

- Staan `mail.ronde`, `mail.ronde.schaduw` en `todo.postgres` in productie aan? In welke stand staan de beleidssleutels `koppelregel`, `projectlog`, `projectbijlage` en `planblok`? De vraag naar de sleutel `offertewijziging` staat sinds 21 december 2026 bij mail-weging-en-concepten (open vraag 2).
- Draait de Mac-taak `dzt-mail-portaal` nog naast de mailronde (`mail/mailronde.mjs:3`, `CLAUDE.md:3609`)?
- Is de overstap van Kleine to-do's naar PostgreSQL gedaan? Worden to-do's nog in Notion aangemaakt?
- Is het de bedoeling dat het leren van de duur van een werkblok over iedereen gaat (knelpunt 9)?
- Komt er een manier om een projectlogregel uit de mail met het team te delen (M2 in `mail/projectlog-regel.mjs:4`)?
- Mogen meer werkblokken voor dezelfde todo of stap bestaan (knelpunt 16)?

**Buiten de code**

- De plannen waar de code naar verwijst, staan buiten de repo en zijn niet gelezen: `plannen/mailclient-portaal-3dec.md`, `plannen/mailclient-volwaardig-4dec.md`, `plannen/notion-eruit-18nov.md` en de root-`CLAUDE.md` ("Mail aan projecten", "Vandaag als assistent").
- Hoeveel taken, koppelingen, logregels, bijlagen en werkblokken er in productie zijn gemaakt.

**Niet onderzocht**

- De functies uit andere bestanden die deze module aanroept: `maakPotlood` en `leesAgenda` (`agenda.mjs`), `echteRoute` (`vertrekadres.mjs`), `dagsoort` (`vandaag/moment.mjs`), `fysiekePlek` (`uren.mjs`), `workInboxMessageSql`, `isAutomaat` en `lijktPrive` in detail, `vraagClaudeCli` en `nieuweTekst` (`mail/weging.mjs`), `keurConcept`, `priveGesprek`, `schrijfAfsluiting` (`mail/concepten-ai.mjs`), `maakConcepten`, `antwoordOntvangers`, `verseConcept` (`mail/concepten.mjs`), `klantWoorden`, `LOCATIE`, `LEVERANCIERS` (`kantoor/prijsaanvraag.mjs`), `eigenDeel`, `BEDRAG` (`kantoor/offerte-binnen.mjs`), `maakIssue` (`kantoor/linear.mjs`), `maakTicket` (`werk/routes.mjs`), `leesNotionBron` (`koppeling.mjs`), `toewijzing` en `klantVanAdres` (`klanten/kern.mjs`), de Drive-functies (`drive.mjs`), `factuurLabel` en `bijlage` van de Gmail-dienst.
- Wat `isBaas` in `werk/projectlog.mjs` toelaat.
- De toetsbestanden in detail; alleen de koppen van de blokken zijn gelezen.
- `scripts/droogloop-offertewijziging.mjs` en `scripts/mail.mjs` (alleen de regels over deze module gezien).
