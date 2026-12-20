# Achtergrond en AI: knelpunten

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Waarnemingen met een vindplaats, zonder oplossing.

## Het register

1. **Een ronde die de time-out haalt, loopt door.** Na de wekker telt de ronde als fout `time_out` en komt de taak vrij, maar de functie van de oude ronde wordt niet gestopt (`achtergrond.mjs:155-157`, `achtergrond.mjs:175`). Een volgende ronde van dezelfde taak kan dan starten terwijl de oude nog bezig is. De regel "nooit twee tegelijk" (`achtergrond.mjs:147`) kijkt alleen naar `bezig`.
2. **De stand staat in het geheugen en gaat hooguit eens per minuut naar de database.** Wat in de laatste minuut voor een crash gebeurde kan ontbreken; het commentaar noemt dat zelf (`achtergrond.mjs:14-15`, `achtergrond.mjs:226`).
3. **De hele stand is één rij met één JSON-object.** Elke keer bewaren schrijft alle taken opnieuw (`achtergrond.mjs:219-220`). Er is geen geschiedenis per ronde: alleen de laatste poging, het laatste succes en de laatste fout per taak.
4. **Modelfout is een oordeel per ronde.** Een fout die niet van het model komt telt toch als modelfout als dezelfde ronde elders het model aanriep (`achtergrond.mjs:178`, `achtergrond.mjs:183`; `CLAUDE.md:1062-1063` noemt dit een open punt).
5. **De soort per taak is een lijst met de hand.** `SOORT` staat los van de ronde zelf (`achtergrond.mjs:38-49`). De toets eist alleen dat elke naam in `server.mjs` en `kantoor/motor.mjs` een soort heeft, niet dat de soort klopt met wat de ronde doet (`achtergrond.mjs:491-493`).
6. **De lijst van bestanden die de CLI starten staat vast in de toets.** Komt er een startplek bij of verandert de schrijfwijze van de aanroep, dan hangt het van het patroon in de toets af of dat wordt gezien (`achtergrond.mjs:496-500`).
7. **`wek`, `wekNa` en `legVast` wijzen naar één register per proces.** De verwijzing is een variabele op het niveau van het bestand die het laatst gemaakte register overschrijft (`achtergrond.mjs:211`, `achtergrond.mjs:233`, `achtergrond.mjs:247`).
8. **`wekNa` kijkt hooguit 20 keer met 250 milliseconden ertussen.** Is de rij dan nog niet zichtbaar, dan wordt er niet gewekt en wacht het werk op de vaste tik (`achtergrond.mjs:256-259`).
9. **Een aanroep van het model buiten een ronde wordt nergens bewaard.** Hij telt niet bij een taak en staat alleen als `klik` in het serverlog; ook dat alleen als de CLI tokens teruggaf (`achtergrond.mjs:104-105`).
10. **De meting van het model staat alleen in het serverlog.** Het commentaar noemt het log de opslag en een bewaartermijn (`achtergrond.mjs:95`); de bewaartermijn zelf staat niet in de gelezen code `[alleen documentatie]`.
11. **`ruimOp` staat in het bestand van het register maar wist tabellen van andere modules.** Sessies en foute inlogpogingen (identiteit), bonnen van opdrachten en afgekeurde webaanvragen (`achtergrond.mjs:270-276`). Het antwoord telt alleen bonnen en sessies (`achtergrond.mjs:275`).
12. **Het scherm leest alleen.** Er is geen manier om vanuit het portaal een taak opnieuw te starten of te stoppen (`app.js:3193-3312`, `achtergrond.mjs:244`).

## De AI-route

13. **De sleutel van de instelling past niet op de controle uit de migratie.** De tabel `instelling` eist een sleutel van alleen kleine letters en het streepje laag (`migraties/011-facturen.sql:17`); de code leest en schrijft `ai.route` met een punt (`ai-route.mjs:115`, `ai-route.mjs:218`). Een migratie die de controle verruimt is niet gevonden. Of het schrijven in productie slaagt is `[onbekend]`. Hetzelfde geldt voor de sleutel `feedback.ronde` die de server leest (`server.mjs:2228`).
14. **Een nieuwe stand werkt pas na de volgende ronde.** De server leest de stand elke tien minuten (`server.mjs:1749`); het script meldt dat zelf (`ai-route.mjs:246`). Dat geldt ook voor de stand `uit`.
15. **Een gevraagde route zonder sleutel wordt stil `max`.** De aanroepen gaan dan via de login van de CLI; zichtbaar is dat alleen aan één regel in het serverlog en aan de taak `ai-route` die een fout `geen_sleutel` geeft (`ai-route.mjs:74`, `ai-route.mjs:124-130`).
16. **De stand kan alleen vanaf de opdrachtregel op de server worden gezet.** Er is geen scherm en geen route (`ai-route.mjs:193-248`); een wijziging laat geen rij in de audit achter (zie [regels en grenzen](regels-en-grenzen.md)).
17. **De id's van de modellen staan vast in de code.** Het commentaar zegt dat de id's voor Bedrock niet zijn bevestigd (`ai-route.mjs:26-28`); voor de API-route staan ze in `ai-route.mjs:30`.
18. **De terugval hangt af van het einde van een foutcode.** Alleen codes die eindigen op `login`, `limiet` of `cli_ontbreekt` vallen terug (`ai-route.mjs:34`). De startfuncties maken die code zelf uit de foutregel van de CLI met `foutSoort` (`ai-route.mjs:41-43`); een andere bewoording van de CLI geeft geen terugval.
19. **De configuratiemap van de API-route staat in de tijdelijke map van het systeem** (`ai-route.mjs:58`). In de gelezen code maakt niets die map aan. Wat de CLI doet als de map ontbreekt of wordt opgeruimd is `[onbekend]`.
20. **De melding van een terugval gebruikt één geheugenplek voor alle aanroepers** (`ai-route.mjs:92`, `ai-route.mjs:99`, `ai-route.mjs:104-105`). Wisselen twee aanroepers met verschillende codes elkaar af, dan komt elke wisseling in het log.
21. **De proef staat in het bestand van de route maar heeft geen toets op het starten van de CLI** (`ai-route.mjs:137-166`; alleen `proefUitkomst` wordt getoetst, `ai-route.mjs:313-328`). In de zoekvraag van de proef staat een productnaam hard (`ai-route.mjs:164`).

## Het privacyfilter

22. **Een naam die alleen in lopende tekst staat en in geen lijst of mailkop, blijft staan.** Het commentaar noemt dat zelf (`privacyfilter.mjs:22-23`).
23. **Valse treffers bij de vaste patronen.** Een versienummer met vier delen telt als IP-adres en een rij van tien cijfers die met 0 begint als telefoonnummer (`privacyfilter.mjs:24-25`, `privacyfilter.mjs:59-61`).
24. **Elke schrijfwijze krijgt een eigen code.** De voornaam en de hele naam van dezelfde persoon zijn voor het model twee verschillende codes (`privacyfilter.mjs:20-21`).
25. **Niet elke weg naar het model gaat door het filter.** Zoek uit, `vraagBeeld` en de proef van de route gaan er bewust niet doorheen (`privacyfilter.mjs:13-15`, `achtergrond.mjs:501-507`); namen in foto's, audio en sessies van Claude Code blijven er ook buiten (`privacyfilter.mjs:15`).
26. **Twee regimes naast elkaar.** De startfuncties volgen de stand uit de instelling (`privacyfilter.mjs:199-216`). Twee plekken in andere modules bouwen per aanroep een eigen filter en maskeren altijd, los van die stand (`werk/troubleshoot.mjs:193-195`, `vraagdzt/vraag.mjs:140-146`).
27. **Alleen het serverproces heeft een geladen filter.** Een los script dat een startfunctie aanroept, filtert niet (`privacyfilter.mjs:16-17`, `privacyfilter.mjs:187`).
28. **De namenlijst is hooguit tien minuten oud** (`server.mjs:1746`). Een klant of contactpersoon die net is toegevoegd, staat tot de volgende ronde niet in de lijst.
29. **Met de stand `aan` en een fout van het filter gaat er niets naar het model.** Zonder geladen lijst faalt dan elke aanroep van de startfuncties tot een ronde het filter wel bouwt (`privacyfilter.mjs:205`, `privacyfilter.mjs:233`, `privacyfilter.mjs:242`).
30. **Namen en woorden hard in de code.** De eigen namen en het eigen domein (`privacyfilter.mjs:27-28`, namen niet overgenomen) en een lijst algemene woorden die volgens het commentaar is nagelopen op de echte klantenlijst (`privacyfilter.mjs:36-43`, niet overgenomen). Verandert de klantenlijst, dan verandert de lijst niet mee.
31. **Een naam met een aanhalingsteken, een backslash of een apenstaartje wordt overgeslagen** (`privacyfilter.mjs:88`); zo'n naam blijft in de tekst staan, tenzij een vast patroon hem vangt.
32. **De stand begint zonder rij op `uit`** (`privacyfilter.mjs:187`, `privacyfilter.mjs:239`). Of het filter in productie in de schaduw of aan staat, is uit de code niet af te leiden `[onbekend]`.

## Push

33. **Het dagbudget van de vraag-push telt alle rijen in `push_bericht` van die dag**, van alle personen en alle soorten samen (`push.mjs:122-123`). De rijen van de soort `stil` uit een andere module tellen mee (`mail/stil.mjs:175`, `mail/stil.mjs:182`).
34. **Een bericht dat tussen vastleggen en versturen strandt, komt niet meer.** De rij staat er met de stand `bezig` voordat het versturen begint (`push.mjs:148-151`); een latere ronde slaat het gesprek over omdat de rij bestaat (`push.mjs:140`).
35. **Een onzekere afloop wordt nooit opnieuw geprobeerd.** Een time-out, 429 of een status van 500 of hoger geeft `onbekend` en daar blijft het bij (`push.mjs:9`, `push.mjs:62`, `push.mjs:84`).
36. **De vlag en de stille uren worden één keer per ronde gelezen**, niet per bericht (`push.mjs:118-119`); het commentaar bovenaan zegt "vlak voor elke verzending" (`push.mjs:7`).
37. **De stille uren staan vast in de code** en gelden voor elke ontvanger gelijk: voor 8 uur en vanaf 20 uur Nederlandse tijd, zonder weekend of feestdag (`push.mjs:16`, `push.mjs:100-101`).
38. **Een melding gaat naar alle toestellen van een persoon**, ook naar een toestel dat in een andere app is aangemeld (`push.mjs:154`, `push.mjs:17-19`). De kolommen per app op `push_toestel` spelen in `pushRonde` geen rol.
39. **De module heeft geen eigen route om een toestel aan te melden.** Drie andere modules doen dat elk met een eigen route en gebruiken alleen `keurInschrijving` (`mail/routes.mjs:636-650`, `learning/routes.mjs:389`, `urenapp/routes.mjs:449`).
40. **Het bijwerken van `verlopen` en `laatst_ok` doet elke aanroeper van `stuurPush` zelf** (`push.mjs:158-159`). Of elke aanroeper dat doet is niet nagelopen `[onbekend]`.
41. **Het adres van Command staat hard in de code** (`push.mjs:22`).
42. **De ontvanger "eigenaar" wordt herkend aan een e-mailadres** dat de server meegeeft (`push.mjs:143-144`, `server.mjs:1907`).
43. **Nieuwe VAPID-sleutels maken alle aangemelde toestellen onbruikbaar**; het script weigert daarom een tweede keer (`scripts/mail.mjs:52-53`). Een weg om de sleutels te vervangen staat niet in de gelezen code.

## Over de vier onderdelen heen

44. **Vier onderdelen in één module die elkaar weinig gebruiken.** `ai-route.mjs` gebruikt `telModel` alleen in de proef (`ai-route.mjs:142`); `push.mjs` gebruikt de andere drie niet (`push.mjs:11-13`); de samenhang zit in de startfuncties van andere modules en in de toets van `achtergrond.mjs` die hun bron leest (`achtergrond.mjs:489-507`).
45. **De toetsen staan in de bronbestanden zelf** achter de vlag `--toets` (`achtergrond.mjs:278`, `ai-route.mjs:250`, `privacyfilter.mjs:273`); `push.mjs` heeft geen eigen toets en wordt getoetst vanuit `mail/toets.mjs` en `locatie/toets.mjs`.
