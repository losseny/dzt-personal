# Care: open vragen en niet onderzocht

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Welke stand hebben `care.reis`, `care.reis.schaduw`, `care.rapport`, `care.mail`, `care.mail.auto` en `werk.schrijver` in productie?
2. Is het geheim `smtp-relay` gezet, zodat de relay echt verstuurt?
3. Welke welkomstmail is de bedoelde: het concept van de reis (onboarding van Neryx) of de mail via de relay op `/carerapport`, of allebei (knelpunt 1)?
4. Hoort het moment Termijn factureren op Open naast de rij Care factureren (knelpunt 10)?
5. Moet een rapport per maand ook een Health Check-moment sluiten (knelpunt 8)?
6. Is de volle termijn voor een kortere laatste periode nog de keuze (`CLAUDE.md:726`)?
7. Moet de factuurklant na het maken kunnen wijzigen (knelpunt 3)?
8. Wie maakt de melding naar het doorloopmenu (`#caremaken/<id>`)? In de code is geen plek gevonden die hem maakt.

## Buiten de code

- Hoeveel contracten, momenten, rapporten en mails er in productie zijn en in welke stand.
- De plannen in `plannen/` waar de code naar verwijst (buiten de repo).
- De sjablonen in `templates/neryx-onboarding` en `templates/care-kwartaalrapport` in een andere repo (`care/onboardingmail.mjs:3`, `CLAUDE.md:3150`).

## Niet onderzocht

- `hulp.mjs` (`vlag`, `audit`, `klantInTekst`), `factuur_pdf.mjs` (`maakPdf`), `klantportaal/klantmail.mjs` (`maakMail`), `werk/routes.mjs` (`maakTicket`), `mail/concepten.mjs`, `sales.mjs` (`leesPdf`, de rest van `statusWissel`), `stuurViaRelay`, `vraagClaudeCli`, `achtergrond.mjs` (`elke`), `dzt-schil.js` (`api`).
- `care/rapport.css` na de kop; de toetsbestanden regel voor regel.
- Hoe My DZT de Care-rapporten en contracten toont (module klantportaal).
- De regelmotor van Open (module regels-en-ketens) en de lijst Open zelf (module vandaag-en-dag).
