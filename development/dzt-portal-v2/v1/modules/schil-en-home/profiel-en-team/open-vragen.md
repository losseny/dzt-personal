# Profiel en team: open vragen en niet onderzocht

**Module:** [Profiel en team](profiel-en-team.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Alleen een mens kan dit beantwoorden

1. Moet het dagplan van Je dag (plan, afvinken, doel, klanten van de week, nieuws plaatsen) op het portaal terugkomen, of is het met het uit beeld halen van Command bewust vervallen? De code zegt het niet (`app.js:112-122`).
2. Hetzelfde voor de watchtower: waar kijkt de eigenaar of een begeleider nu naar de dag van een teamlid?
3. Is het dashboard op `/dashboard` nog in gebruik door het team, nu de knop naar `/tekst` gaat (`dzt-schil.js:1007-1013`)?
4. Wat is de bedoeling van de eindstand van een seizoen: wordt die ergens vastgelegd of uitgereikt buiten het portaal?
5. Is het de bedoeling dat de moeilijkheid ook voor werkitems van de soort `dev` geldt (`seizoen/routes.mjs:74`)?
6. De grenzen van Wie is waar staan volgens het commentaar in een `CLAUDE.md` buiten de repo (`wieiswaar/routes.mjs:2`); die is niet gelezen.

## Buiten de code: de stand in productie

1. De stand van `seizoen.push` en `seizoen.push.schaduw`.
2. Of er een account met de rol `kantoorscherm` bestaat en op welk scherm het draait.
3. Welke bronnen in `wieiswaar_bron` staan, of een bron seinen stuurt en voor wie `wieiswaar.wifi:<id>` aan staat.
4. Of het beleid `aanwezig` van de module werknemers-en-locatie aan staat (van invloed op de stand van de eigenaar).
5. Of de taak `seizoen-moeilijkheid` loopt en wat hij tot nu toe heeft gezet.
6. Welke rollen in productie het recht `nieuws.schrijven` en `werk.gebruiken` hebben.
7. Hoeveel mensen `app.dztechnologies.dev` nog gebruiken zonder te worden doorgestuurd.

## Niet onderzocht

1. De functies van andere modules waar deze module op leunt: `agendaSuggesties`, `fysiekePlek`, `klantVan`, `wachtOpJou`, `leesOpenWerk`, `groep`, `metVerlof`, `huidig`, `stuurPush`, `vraagClaudeCli`, `dagplan`, `taakIn`, `inLearning`, `learning.zicht`, `vertrek.doel` en `vertrek.meet`. Hun gedrag is overgenomen uit de naam en het commentaar op de plek van gebruik.
2. De mutatielaag van de server (transactie, bon, de grens op tegelijk lopende mutaties) en hoe `csrf` en `lees` werken bij het sein.
3. Op welke hosts behalve het portaal en Werk de routes van deze module bereikbaar zijn; alleen `PORTAAL_PAD`, `WERK_PAD`, `UREN_PAD` en `STAGIAIR_ROUTES` zijn bekeken.
4. De oudere versies van de view `seizoen_punt` in `migraties/1137-stagepool.sql` en `migraties/1151-projectstap-enige-taak.sql`.
5. De toetsbestanden regel voor regel; alleen de kopregels van de blokken.
6. De opbouw van Home (waar de kaart van de eigen stand, het nieuws en het seizoen precies staan per rol) en het mechanisme van `dztOffline`; die horen bij de modules `home` en `schil`.
7. De plannen in `plannen/` waar de commentaren naar verwijzen; die staan buiten de repo.
8. Of `dashboard_lezen` in de MCP iets van deze module gebruikt.
9. De stijl (CSS) van de schermen en de toegankelijkheid.
