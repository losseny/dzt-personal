# Tweede lezer: schil-en-home

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 1565 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [PRF-19 Wie is er op kantoor: de stand uit de agenda](../../modules/schil-en-home/profiel-en-team/functionaliteiten/prf-19-wie-is-er-op-kantoor-de-stand-uit-de-agenda.md) | Regels | Het teambord en Wie is waar gebruiken dezelfde functies (`teambord/routes.mjs:18-19`, `wieiswaar/routes.mjs:20-21`). | klopt deels | Beide importeren `leesTeamVandaag` en `buitenWerktijd` (teambord/routes.mjs:18-19, wieiswaar/routes.mjs:20-21). Alleen het teambord gebruikt ook `standVan` (teambord/routes.mjs:58). Wie is waar bepaalt de plek met eigen regels (wieiswaar/routes.mjs:7-11) en gebruikt de standregels van PRF-19 dus niet. |
| 2 | [SCH-12 Groepen in het menu: in- en uitklappen en door naar de Home van de sectie](../../modules/schil-en-home/schil/functionaliteiten/portaalmenu/sch-12-groepen-in-het-menu.md) | Routes, functie of taak | geen route. In `teken` (`dzt-schil.js:896-916`). | klopt | `teken` begint op dzt-schil.js:892; 896-916 is het deel met de groepen, het in- en uitklappen (dzt-menu) en de link naar `/#sectie/...`. |
| 3 | [SCH-41 App-iconen en het witte logo](../../modules/schil-en-home/schil/functionaliteiten/stijl-en-iconen/sch-41-app-iconen-en-logo.md) | Wie | iedereen; `/logo-wit.png` wordt zonder aanmelding geserveerd (`server.mjs:1326`) | klopt | server.mjs:1326 serveert `/logo-wit.png` met een GET vóór de aanmelding (commentaar op 1320 en 1324). |
| 4 | [SCH-48 De lijst van eigen documenten en de PDF openen](../../modules/schil-en-home/schil/functionaliteiten/huisstijl/sch-48-eigen-documenten-en-de-pdf-openen.md) | Regels | de lijst geeft id, versie, soort, lezer, titel, pagina's, groen, het moment en de naam van de maker, nieuwste eerst, ten hoogste 200 (`huisstijl/routes.mjs:145-146`) | klopt | huisstijl/routes.mjs:145-146: precies die kolommen, `ORDER BY d.id DESC LIMIT 200`; de eigenaar ziet alles, een ander alleen de eigen documenten. |
| 5 | [HOM-59 Een Home per sectie: tegels per groep van het menu](../../modules/schil-en-home/home/functionaliteiten/sectie/hom-59-een-home-per-sectie.md) | Regels | Een tegel met `toon` `let` of `rood` krijgt een rand (`portaal/portaal.js:2469`) | klopt deels | portaal.js:2469 geeft de tegel alleen de klasse `sectie-let` of `sectie-rood`. De rand zelf (een schaduw van 3px links) staat in de CSS in portaal/portaal.html:268-269. |
| 6 | [HOM-29 Nieuwe en oude Home: twee vormen met een wisselknop](../../modules/schil-en-home/home/functionaliteiten/home/hom-29-nieuwe-en-oude-home.md) | Regels | De rustige Home van de eigenaar laat in de oude vorm de tegels, de beta-tekst, Postvak, Seizoen en Nieuws weg (`portaal/portaal.js:797-799`). | klopt | In de oude vorm (na de tak `skin === 'nieuw'`, portaal.js:481) laat `rustig` op 797-799 de tegels, de beta-tekst, `postPan`, `rang` (Seizoen) en `nieuws` weg. |
| 7 | [PRF-29 De moeilijkheid schatten door het model](../../modules/schil-en-home/profiel-en-team/functionaliteiten/prf-29-de-moeilijkheid-schatten-door-het-model.md) | Regels | Uit het antwoord telt alleen JSON met bekende id's en een van de vier niveaus; de rest blijft leeg en komt een volgende ronde terug (`seizoen/routes.mjs:96-101`) | klopt | seizoen/routes.mjs:96-101: JSON uit het antwoord, alleen ids uit de opgehaalde lijst en een waarde uit `NIVEAUS`; de rest wordt niet gezet en blijft `moeilijkheid IS NULL`. |
| 8 | [HOM-31 Het eigen menu van de persoonlijke Home](../../modules/schil-en-home/home/functionaliteiten/home/hom-31-het-menu-van-de-persoonlijke-home.md) | Regels | Recent geopend houdt hooguit drie links bij in het geheugen van de pagina (`portaal/portaal.js:862-870`) | klopt | portaal.js:862-870: de lijst `recent` in het geheugen, nieuwste vooraan en `recent.splice(3)`. |
| 9 | [SCH-36 Kennisartikelen offline bewaren](../../modules/schil-en-home/schil/functionaliteiten/offline/sch-36-kennisartikelen-offline-bewaren.md) | Regels | de artikelen staan in de Cache-opslag `dzt-kennis`, één stuk per artikel met zijn plaatjes; in `localStorage` staat alleen `dzt.off.kennis`, het moment van de laatste verversing (`dzt-schil.js:244-246`, `dzt-schil.js:282`) | klopt | dzt-schil.js:244-246 (Cache `dzt-kennis`, één stuk per artikel met plaatjes, in localStorage alleen het merkteken) en 282 (`zet('kennis', Date.now())`, met voorvoegsel `dzt.off.` van regel 235). |
| 10 | [HOM-22 Meldingen op dit toestel aanzetten](../../modules/schil-en-home/home/functionaliteiten/home/hom-22-meldingen-op-dit-toestel-aanzetten.md) | Stand in v1 | aan (`portaal/portaal.js:1203-1280`) | klopt | `meldingKaart` op portaal.js:1237-1280 zonder vlag, en Home roept hem aan (797). Het bereik 1203-1280 bevat ook `aanwezigKaart` (1214-1235), die hier niet bij hoort. |
| 11 | [HOM-28 Geld op Home](../../modules/schil-en-home/home/functionaliteiten/home/hom-28-geld-op-home.md) | Stand in v1 | aan (`portaal/portaal.js:177-192`) | klopt | portaal.js:177-192 vraagt `/api/financienkort` en tekent het paneel Geld zonder vlag; volgens het commentaar geeft de route alleen de eigenaar iets. |
| 12 | [PRF-12 Het doel van de week zetten en afvinken](../../modules/schil-en-home/profiel-en-team/functionaliteiten/prf-12-het-doel-van-de-week-zetten-en-afvinken.md) | Regels | De database heeft daarnaast eigen regels per rij (`migraties/1015-nieuws-doel.sql:39-45`). | klopt | 1015-nieuws-doel.sql:39-45: RLS aan op `learning.doel` met de policies lezen, zetten, wijzigen en zelf. |
| 13 | [PRF-13 Team (watchtower): een kaart per persoon](../../modules/schil-en-home/profiel-en-team/functionaliteiten/prf-13-team-watchtower-een-kaart-per-persoon.md) | Regels | Het scherm sorteert wie aandacht vraagt vooraan (`app.js:1497`, `app.js:1509`) en biedt op de pagina van een persoon het zetten van een doel (PRF-12) en voor een stagiair knoppen van Learning (`app.js:1537-1538`, `app.js:1554-1556`). | klopt deels | Sorteren klopt (app.js:1497 `teamErnst`, 1509 `sort`) en de Learning-knoppen voor een stagiair op 1554-1556 (`dagerbij`). Maar 1537-1538 is de knop Weghalen (`dagweg`) van een taak, niet het doel. Het zetten van een doel staat op app.js:1546-1548. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 10 |
| klopt deels | 3 |
| klopt niet | 0 |

De fouten zitten in de vindplaats, niet in de kern: een bewering wijst naar een klasse terwijl het gedrag in de CSS staat (5), of noemt regels die over iets anders gaan (13). Bij 1 is "dezelfde functies" te ruim: Wie is waar deelt maar twee van de drie functies.
