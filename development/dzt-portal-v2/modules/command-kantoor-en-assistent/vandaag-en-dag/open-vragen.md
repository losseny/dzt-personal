# Vandaag en dag: open vragen en niet onderzocht

**Module:** [Vandaag en dag](vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Voor Dennie of Losseny

- Staan de bundels, urgent en het weekbericht in productie aan? Is de vertrekmelding uit de schaduw (`cc.push.vertrek`)? De migratie begint in de schaduw met "5 dagen schaduw" als afspraak (`migraties/513-push-vertrek.sql:3-4`, `CLAUDE.md:1395`).
- Is `mail.weging` aan, zodat de kern per mail op Open werkt (`server.mjs:619`)?
- Is Je dag (`#dagbeeld`) na 19 december 2026 nog nodig? En het oude scherm Vandaag (`app.js:3631`, `app.js:366-367`)?
- Waar staan de todo's: in Notion of in DZT (`vandaag/todo.mjs:69`, `mcp-tools.mjs:193`)?
- Welke collega's horen bij Doorzetten en bij wie het doet (`kantoor/linear.mjs` `COLLEGAS`, `vandaag/wie.mjs:15-19`)?

## Buiten de code

- Hoeveel Routes-vragen er per dag echt gebruikt worden en wat de grens van Google is (`dag/routes.mjs:55-58`).
- Hoe vaak de server herstart en dus hoe vaak staat in het geheugen verloren gaat (zie [knelpunten](knelpunten.md), punt 4).

## Niet onderzocht

- `app.js` buiten de regels in [vandaag-en-dag.md](vandaag-en-dag.md); `jedag.js` (de opening en de voorstellen; module command).
- `kantoor/linear.mjs`, `kantoor/kern.mjs`, `kantoor/bronnen.mjs` (`zakelijkVoorChief`, `leesStand`), `mail/notion-todo.mjs`, `mail/planblok.mjs`, `werk/lezers.mjs`, `werk/signalen.mjs`, `uren.mjs`: alleen als koppeling gebruikt.
- De binnenkant van `dag/kern.mjs` (behalve de gelezen functies en constanten), `dag/reis.mjs` (de lezers), `dag/voorbereiding.mjs` (behalve `checkVoor`, de SQL en de kop), `dag/denktank.mjs` (`SOORTEN` en de keuring), `dag/agendapunt.mjs` (behalve de kop en de functienamen) en `voorbereiding.mjs` (behalve de kop en de functienamen).
- Van de toetsbestanden alleen de koppen van de blokken.
- Waar de denktank in het weekbericht wordt aangeroepen (`dag/denktank.mjs:2-4`): niet gevonden in de gelezen bestanden.
- `docs/ontwerp-je-dag.md`, `docs/plan-vandaag-assistent.md` en `docs/voorstel-doorzetten-inplannen.md` zijn niet gelezen.
