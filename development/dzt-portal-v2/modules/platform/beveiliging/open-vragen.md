# Beveiliging: open vragen en niet onderzocht

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- In welke stand staat de bot in productie: `uit`, `schaduw` of `aan`? Staan `beveiliging.mail`, `beveiliging.voorstel` en `beveiliging.teammail` aan (zie [flags en instellingen](flags-en-instellingen.md))?
- Is er in productie ooit een dagmail of een teammail aangekomen? Met welke stand staat hij in `beveiliging_dagmail` en `beveiliging_teammail` (zie [knelpunten](knelpunten.md) punt 1)?
- Is het de bedoeling dat een klant met contract ook een mailvoorstel krijgt, terwijl de toelichting van de vlag alleen klanten zonder contract noemt (zie [verschillen tussen documentatie en code](verschillen-documentatie-en-code.md))?
- Moet een weggezette treffer (de stand `nee`) terug kunnen?
- Wie mag de softwareversies per apparaat zetten: iedereen met `werk.gebruiken` bij elk apparaat, of alleen bij eigen projecten?
- Komt de bron `neryx` voor softwareversies er nog (`migraties/1435-securitybot.sql:46-47`)?
- Wat stond er in de keuzes K1 tot en met K7 van het plan?
- Worden de vaste minuten van de raming nog bijgesteld aan de hand van echte uren (`beveiliging/match.mjs:183`)?

Buiten de code:

- De stand van de database: aantallen meldingen, treffers per stand, ingevulde softwareversies en de stand van de cursors per bron.
- Of de drie bronnen hun gegevens nog leveren in de vorm die de lezers verwachten; de lezers zijn volgens het commentaar nagebouwd uit antwoorden van 14 december 2026 (`beveiliging/bronnen.mjs:4`).
- Het plan `plannen/securitybot-14dec.md` (`beveiliging/bot.mjs:2`) staat niet in de repo.
- De twee kennisartikelen waar de teksten naar verwijzen (`werk/scherm.js:1435`, `beveiliging/melding.mjs:204`).
- Welke rollen in productie `werk.gebruiken` en `cc.eigenaar` hebben (zie de kanttekening in [inventaris/rechten.md](../../../inventaris/rechten.md)).
- Het geheim `smtp-relay` en de instelling van de Workspace-relay (`werk/escalatie.mjs:105`).

Niet onderzocht in de code:

- `beveiliging/toets.mjs` is niet regel voor regel gelezen: de regels 1-40, de commentaarregels van de blokken en de regels 211-216, 286-292 en 322-336.
- De inhoud van `beveiliging/fixtures/` (acht JSON-bestanden).
- Van andere modules alleen de genoemde regels: `werk/routes.mjs` (`maakTicket`, tot regel 108), `werk/escalatie.mjs` (`dienstNu`, `relayMail`, de uitzondering voor de bot), `werk/kern.mjs` (`CARE_SQL`), `klantportaal/smtp.mjs` (`stuurViaRelay`), `voortgang/routes.mjs` (`contactenVan`, `mailboxVan`), `mail/stapel.mjs` (de kaart van het voorstel), `klantportaal/routes.mjs` en `klantportaal/scherm.js` (het tabblad Security), `portaal/portaal.js` (de regel op Home), `licentie/licentie.mjs` (de lezer van `projectdoc_software`).
- Niet gelezen: `huisstijl/mail.mjs` (`mailHtml`, `mailTekst`), `mail/concepten.mjs` (`maakConcepten`), `mail/gmail-dienst.mjs` (`metTransactie`), `mail/planblok.mjs` (`feestdag`), `mail/weging.mjs` (`vraagClaudeCli`), `hulp.mjs` (`audit`, `eis`, `isId`, `mag`, `vlag`), `db.mjs` (`openDb`), de route `POST /api/offerteconcept` en de migraties van tabellen van andere modules.
- De laag om de routes in `server.mjs` (aanmelden, transactie, `Idempotency-Key`, de sloten per host) is alleen gelezen op de regels 213, 250, 316, 1063-1066 en 2190-2200.
- Het scherm is gelezen in de code, niet bekeken in een browser.
