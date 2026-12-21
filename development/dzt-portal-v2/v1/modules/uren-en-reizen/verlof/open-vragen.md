# Verlof: open vragen

**Module:** [Verlof](verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor een mens (Dennie, Losseny)

1. Staat `verlof.team` in productie aan, of nog alleen `verlof` voor de eigenaar?
2. Hebben alle medewerkers met een HR-map contracturen in HR? `npm run verlof -- stand` noemt wie niet (`verlof/beheer.mjs:15-17`).
3. Horen vrije uren van het saldo mee te tellen als verlof in de overwerkweek (knelpunt 2)?
4. Mag vakantie boven het verlofrecht gaan en mogen aanvragen elkaar overlappen (knelpunten 3 en 4)?
5. Moet een goedgekeurde aanvraag nog terug te draaien zijn (knelpunt 5)?
6. Vervalt het saldo of het verlofrecht ooit, of gaat het over naar een volgend jaar? De code kent geen van beide (`verlof/routes.mjs:56-58`, `verlof/routes.mjs:65-84`).
7. Wat staat er in de `CLAUDE.md` buiten de repo onder "Verlof, vrije uren en overwerk in het portaal" (`verlof/routes.mjs:2`)?

## Buiten de code

8. De stand van de vlaggen en het aantal aanvragen in productie: niet onderzocht.
9. Of `/api/verlof` op andere hosts dan `uren.` en het portaal bereikbaar is en gebruikt wordt `[onbekend]`.

## Niet onderzocht

10. De rechten op `PUT /api/hr/:id` (module HR).
11. Het hele toetsbestand regel voor regel; alleen de kopregels en commentaren.
12. Wat de waarde 76 in `bouwpoort.json:95` betekent.
