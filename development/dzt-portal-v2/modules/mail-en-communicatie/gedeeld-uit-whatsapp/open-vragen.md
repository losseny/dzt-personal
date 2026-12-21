# Gedeeld uit WhatsApp: open vragen

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens

1. Wordt de opdracht Naar DZT op de iPhone gebruikt en wordt er ook vanaf Android gedeeld?
2. Is het de bedoeling dat Opnieuw de ronde niet meteen start (knelpunt 1)?
3. Moeten gedeelde berichten ooit worden opgeruimd (knelpunt 9)?
4. Is het de bedoeling dat de hele lijst van actieve klanten per bericht naar het model gaat (knelpunt 8)?

## Buiten de code

5. Hoe staan de schakelaars `werk` en `werk.schrijver` in productie? Zonder beide kan er geen ticket komen (`deel/routes.mjs:113`).
6. Hoeveel toestelsleutels zijn er actief en hoeveel berichten staan er per status (`npm run deel -- stand`, `scripts/deel.mjs:27-30`)?
7. Staat het pad `api/deel` in de Access-app van Cloudflare, zoals de handleiding vraagt (`docs/deel-iphone.md:24-28`)?

## Niet onderzocht

8. `vraagClaudeStroom` (`kantoor/motor.mjs`): welk model, wat er na de `timeoutMs` gebeurt, of er kosten per ronde worden vastgelegd.
9. De query `TEAM` (`werk/kern.mjs`): wie er in de lijst voor de toewijzing staan.
10. Of `POST /api/deel` op `portal.dztechnologies.dev` en `uren.dztechnologies.dev` bereikbaar is (de sloten in `server.mjs:1333-1404`).
11. Of de server dubbele verzoeken met dezelfde `Idempotency-Key` weert voor `POST /api/gedeeld` uit de wachtrij.
12. Of een ticket met toewijzing elders een melding of push geeft.
13. De rest van de wachtrij van Werk (versturen, mislukken, opnieuw proberen): module `werk-scherm`.
