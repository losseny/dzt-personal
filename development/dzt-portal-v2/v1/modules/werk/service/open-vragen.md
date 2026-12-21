# Service: open vragen en niet onderzocht

**Module:** [Service](service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Welke flags staan in productie aan: `werk`, `werk.schrijver`, `werk.intake`, `werk.intake.schaduw`, `werk.intake.heropen`, `werk.antwoord`, `werk.brug`, `werk.push`, `werk.terugkerend`, `werk.stagepool`, `werk.storing*`, `support.escalatie*`, `cc.triage*` en de instelling `troubleshoot`? De beginwaarden staan in [flags-en-instellingen.md](flags-en-instellingen.md).
2. Is de supportmailbox gekoppeld en staat de intake aan, of loopt de supportmail nog via de brug uit Linear? `CLAUDE.md:2550` zegt dat de brug uit staat.
3. Is de regel heropenen bij een klantmail bevestigd (`werk/support.mjs:9-10`, `CLAUDE.md:2557`)?
4. Is Linear opgezegd en zijn alle bijlagen binnen (`CLAUDE.md`, DZT Werk: bijlagen uit Linear)?
5. Draait de triagezeef nog, of staat `cc.triage` uit sinds de overstap (`werk/OVERSTAP.md:41`)?
6. Hoe vaak geeft de herkenning van klant of apparaat op woorden een lege of verkeerde koppeling (knelpunt 4)?
7. Welke versie van de escalatie geldt als bedoeld: de documentatie of de code van 18 december 2026 (zie [verschillen](verschillen-documentatie-en-code.md))?
8. Hoeveel tickets, apparaten, ruisregels en sjablonen staan er in productie? Niet geteld; geen getal in de code.
9. Hoe is een overdracht van werk in productie gemaakt, nu het scherm geen knop heeft om er een te maken (SVC-63)? Staat `werk.overdracht` in productie aan?
10. Is de droogloop van de intake na 19 december 2026 opnieuw gedraaid? Hoe verhoudt de uitkomst zich tot de schaduwweek (SVC-65)?
11. Leest `importKoppeling` de klanten uit `crm_pagina`, zoals de uitvoer van de droogloop zegt (`scripts/intake-droogloop.mjs:77`)? `klanten/routes.mjs` `notionData` is niet gelezen.
12. Hoort het leiderschap van een project bij de overdracht? De code neemt het mee, `CLAUDE.md:2822` zegt van niet (zie [verschillen](verschillen-documentatie-en-code.md)). Deze vraag stond tot 21 december 2026 bij Projecten.
13. Hoeveel overdrachten en verzoeken om een update zijn er in productie? Niet geteld. Het deel over overdrachten stond tot 21 december 2026 bij Projecten.

## Niet onderzocht

- De Gmail-sync die `support_bericht` vult en `supportConcept` (`mail/gmail/index.mjs`); `bouwBericht` en `handtekeningVan` (`gmail.mjs`).
- `push.mjs` (`stuurPush`, `stilUur`), `privacyfilter.mjs`, `kantoor/zoekvraag.mjs`, `kantoor/motor.mjs` (de onderzoeker), `kantoor/linear.mjs` (`COLLEGAS`, `maakIssue`), `licentie/licentie.mjs` (`careMeldingUit`), `mail/planblok.mjs` (`feestdag`), `klantportaal/smtp.mjs`.
- `scripts/werk.mjs` buiten de lijst van opdrachten.
- De toetsbestanden regel voor regel; de hoofdtoets `toets.mjs` op blokken over Service.
- De plannen in `plannen/` waar de code naar verwijst; die staan buiten de repo.
- Wat de afnemers buiten Service met `maakTicket`, de lezers en de signalen doen (alleen de imports zijn gezien).
- `docs/overdracht/` alleen op naam gezien, niet gelezen (stond tot 21 december 2026 bij Projecten).
- Het scherm Beveiliging en Wat we al weten in het ticketdetail (modules securitybot en Vraag DZT).
