# Werknemers en locatie: open vragen

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor de eigenaar of de beheerder

1. Hoe staan in productie `werknemers`, `werknemers.belletje`, `aanwezig`, `kantoor.herinnering` en `todo.postgres`? Is de proefweek van het belletje voorbij (`migraties/1293-werknemers.sql:40`)?
2. Welke werkplekken en toestellen hebben een actieve sleutel? Op welke computers staat de hook in `~/.claude/settings.json`?
3. Zijn de open vragen 1, 2, 3, 5 en 6 uit `docs/plan-locatie-assistent.md` §0.14 beantwoord? De code volgt de standaard: vóór 09:00 geen rust, weekend en feestdag wel rust (`locatie/kern.mjs:45-46`).
4. Is het de bedoeling dat de herinnering bij aankomst ook in `schaduw` uitgaat ([knelpunt 12](knelpunten.md))?
5. Staat het sein in de praktijk open op het portaal-adres en op `app.dztechnologies.dev` ([verschillen](verschillen-documentatie-en-code.md))?

## Buiten de code

6. De instellingen van Cloudflare Access en de opdrachten op de telefoon staan in `docs/aanwezigheid-iphone.md` en buiten de repo; niet gelezen.
7. Het plan `plannen/ai-werknemers-dashboard-24nov.md` en de root-`CLAUDE.md` met de keuzes voor de locatie staan buiten deze repo; niet gelezen.
8. Hoe lang logs in productie blijven en waar `logs/` staat (`herstart.mjs:48`, `herstart.mjs:55`).

## Niet onderzocht

9. `stuurPush`, `commandLink`, `naarTodo` en `vlag` zijn niet gelezen; hun gedrag is aangenomen uit de naam en het commentaar.
10. De stijl van het scherm Werknemers (klassen `wn-…`) en het gedrag van de chip en de avondstand in een browser.
11. Of `wieiswaar/routes.mjs` de stand van de locatie leest; alleen het commentaar noemt het (`wieiswaar/routes.mjs:10`).
12. De delen van `docs/plan-locatie-assistent.md` na §0 (fase 1 en 2): die zijn niet gebouwd in `locatie/` op het meetpunt (`locatie/kern.mjs:1`, `locatie/routes.mjs:1`); niet nagelopen of er elders iets van bestaat.
