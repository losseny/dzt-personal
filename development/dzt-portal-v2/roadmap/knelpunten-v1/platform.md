# Knelpunten van v1: Platform

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `v1/scripts/knelpunten.py`.

**Hoort bij:** [knelpunten-v1.md](knelpunten-v1.md).

Waarnemingen uit de ontleding van v1, zonder oplossing. Per knelpunt alleen de titel; de beschrijving met vindplaatsen staat in het bestand van de module.

## achtergrond-en-ai (45)

Bron: [achtergrond-en-ai/knelpunten.md](../../v1/modules/platform/achtergrond-en-ai/knelpunten.md).

- 1. Een ronde die de time-out haalt, loopt door
- 2. De stand staat in het geheugen en gaat hooguit eens per minuut naar de database
- 3. De hele stand is één rij met één JSON-object
- 4. Modelfout is een oordeel per ronde
- 5. De soort per taak is een lijst met de hand
- 6. De lijst van bestanden die de CLI starten staat vast in de toets
- 7. `wek`, `wekNa` en `legVast` wijzen naar één register per proces
- 8. `wekNa` kijkt hooguit 20 keer met 250 milliseconden ertussen
- 9. Een aanroep van het model buiten een ronde wordt nergens bewaard
- 10. De meting van het model staat alleen in het serverlog
- 11. `ruimOp` staat in het bestand van het register maar wist tabellen van andere modules
- 12. Het scherm leest alleen
- 13. De sleutel van de instelling past niet op de controle uit de migratie
- 14. Een nieuwe stand werkt pas na de volgende ronde
- 15. Een gevraagde route zonder sleutel wordt stil `max`
- 16. De stand kan alleen vanaf de opdrachtregel op de server worden gezet
- 17. De id's van de modellen staan vast in de code
- 18. De terugval hangt af van het einde van een foutcode
- 19. De configuratiemap van de API-route staat in de tijdelijke map van het systeem
- 20. De melding van een terugval gebruikt één geheugenplek voor alle aanroepers
- 21. De proef staat in het bestand van de route maar heeft geen toets op het starten van de CLI
- 22. Een naam die alleen in lopende tekst staat en in geen lijst of mailkop, blijft staan
- 23. Valse treffers bij de vaste patronen
- 24. Elke schrijfwijze krijgt een eigen code
- 25. Niet elke weg naar het model gaat door het filter
- 26. Twee regimes naast elkaar
- 27. Alleen het serverproces heeft een geladen filter
- 28. De namenlijst is hooguit tien minuten oud
- 29. Met de stand `aan` en een fout van het filter gaat er niets naar het model
- 30. Namen en woorden hard in de code
- 31. Een naam met een aanhalingsteken, een backslash of een apenstaartje wordt overgeslagen
- 32. De stand begint zonder rij op `uit`
- 33. Het dagbudget van de vraag-push telt alle rijen in `push_bericht` van die dag
- 34. Een bericht dat tussen vastleggen en versturen strandt, komt niet meer
- 35. Een onzekere afloop wordt nooit opnieuw geprobeerd
- 36. De vlag en de stille uren worden één keer per ronde gelezen
- 37. De stille uren staan vast in de code
- 38. Een melding gaat naar alle toestellen van een persoon
- 39. De module heeft geen eigen route om een toestel aan te melden
- 40. Het bijwerken van `verlopen` en `laatst_ok` doet elke aanroeper van `stuurPush` zelf
- 41. Het adres van Command staat hard in de code
- 42. De ontvanger "eigenaar" wordt herkend aan een e-mailadres
- 43. Nieuwe VAPID-sleutels maken alle aangemelde toestellen onbruikbaar
- 44. Vier onderdelen in één module die elkaar weinig gebruiken
- 45. De toetsen staan in de bronbestanden zelf

## beveiliging (19)

Bron: [beveiliging/knelpunten.md](../../v1/modules/platform/beveiliging/knelpunten.md).

- 1. De verzender geeft een andere uitkomst dan de module verwacht
- 2. CVE-records boven de grens en mislukte records worden nooit meer opgehaald
- 3. De KEV-lijst is leeg in de meeste rondes van MSRC en CVE
- 4. Een lege cursor kan niet worden weggeschreven
- 5. Het scherm geeft bij elke fout dezelfde uitleg
- 6. De lijstroute geeft het IP-adres van apparaten mee
- 7. Software per apparaat is alleen op het recht afgeschermd
- 8. De uiterste datum heeft per plek een ander beginpunt
- 9. Werkdagen tellen zonder feestdagen, het mailvenster met
- 10. De raming is een keuze en geen meting; hij bepaalt de offerte
- 11. Namen en vaste gegevens in de code
- 12. Een update wordt herkend aan de ruwe naam van de fabrikant
- 13. Een teammail in de schaduw gaat nooit alsnog weg
- 14. Het mailvoorstel volgt het contract van de eerste treffer
- 15. Weggezet is niet terug te zetten, twee vlaggen hebben geen opdracht
- 16. De samenvatting loopt los van de stand en wordt niet vernieuwd
- 17. Een fout in één stap stopt de rest van de ronde
- 18. Elke ronde matcht alle meldingen van 60 dagen opnieuw
- 19. De bron `neryx` voor softwareversies wordt nergens geschreven

## datamodel (18)

Bron: [datamodel/knelpunten.md](../../v1/modules/platform/datamodel/knelpunten.md).

- 1. De meeste migraties vanaf 1190 hebben geen terugscript
- 2. Alleen de laatste migratie kan terug
- 3. De toetsen op terugdraaien lopen niet meer
- 4. Code en database lopen los van elkaar terug
- 5. Een fout in een migratie houdt de start van de server tegen
- 6. Elke migratie draait in één transactie, zonder grens op de duur
- 7. Een bestand met een andere naam wordt stil overgeslagen
- 8. De volgorde van toepassen is niet de volgorde van schrijven
- 9. De stand van productie kan afwijken van de migraties
- 10. De rechten van de app-rol hangen af van een voorwaarde
- 11. De huidige regel van een functie staat verspreid
- 12. Een `CHECK` met een vaste lijst wordt telkens vervangen
- 13. Namen en adressen staan hard in migraties
- 14. Zes schema's met drie manieren van toegang
- 15. Twee audittabellen
- 16. Tabellen zonder gevonden gebruik
- 17. Het mechanisme laat geen spoor in de audit
- 18. De optie `tot` heeft geen gebruiker

## geheimen-en-koppelingen (21)

Bron: [geheimen-en-koppelingen/knelpunten.md](../../v1/modules/platform/geheimen-en-koppelingen/knelpunten.md).

- 1. De store werkt alleen op Windows
- 2. Niet te onderscheiden waarom een geheim ontbreekt
- 3. Ontsleutelde waarden in het geheugen van het proces
- 4. Elke koude lezing start een proces
- 5. De naam Notion klopt niet meer met de inhoud
- 6. Id's van de bronnen staan hard in de code
- 7. Het scherm toont een tekst zonder getal
- 8. Rijen van het type `deal` in `externe_bron` worden niet meer ververst
- 9. Met de hand koppelen keurt het interne object niet
- 10. Automatisch koppelen kijkt niet naar `actief`
- 11. Lezen bij Notion gebeurt binnen de wijzigende aanvraag
- 12. Een `POST` naar Drive wordt niet herhaald
- 13. Het Client-secret staat in elk Google-geheim
- 14. Namen en adressen in de code
- 15. Dezelfde functie in zeven scripts
- 16. De wachtwoordzin wordt anders gekeurd dan bewaard
- 17. De zelftoets van de store staat niet in de keten
- 18. Eén script vangt een netwerkfout niet af
- 19. `lijstMetPad` haalt alle mappen op die het token ziet
- 20. Een nieuw geheim voor de MCP op afstand werkt pas na herstarten
- 21. Bestaan is alleen een bestand

## identiteit (19)

Bron: [identiteit/knelpunten.md](../../v1/modules/platform/identiteit/knelpunten.md).

- 1. De eigenaar is een e-mailadres in de code
- 2. Vier wegen naar een identiteit, per adres verschillend
- 3. De sloten zijn lange lijsten van paden in één bestand
- 4. De volgorde van de sloten bepaalt de uitkomst
- 5. Rollen zonder rechten
- 6. Rechten in productie kunnen afwijken van de migraties
- 7. Namen in de code en in migraties
- 8. De rollenlijst staat op meer plekken
- 9. Het tweede slot begint in de schaduw
- 10. De status en de lijst passkeys zijn zonder ontgrendeling te lezen
- 11. De teller van foute pogingen loopt niet terug
- 12. Het scherm volgt het slot nog niet
- 13. Het slot hangt aan de code van een andere module
- 14. Staat in het geheugen van het proces
- 15. De tabel `sessie` wordt gedeeld
- 17. Een account wijzigen zonder versiecontrole
- 18. Het scherm Accounts staat alleen in Command
- 19. Een toestel dat de server niet bereikt wordt niet opgeruimd
- 20. Elke nieuwe opslagplek op het toestel moet ook in `opslot.js`

## samenwerking (21)

Bron: [samenwerking/knelpunten.md](../../v1/modules/platform/samenwerking/knelpunten.md).

- 1. Het goedkeurscherm staat in een bestand dat Codex zelf mag publiceren
- 2. Codex draait onder hetzelfde Windows-account als productie
- 3. De goedkeuring en de audit lopen buiten de transactie van de mutatie
- 4. Het Ja wordt bewaard terwijl de vlag uit staat
- 5. De stappen van het script hebben geen audit
- 6. Terugdraaien zonder controle achteraf
- 7. Migratie 1506 heeft geen terugmigratie
- 8. `release.feedback` verwijst niet naar `feedback`
- 9. De versie die draait is de laatste release note, niet de commit
- 10. Gezien controleert niet wat de gebruiker mag zien
- 11. Gezien is het hoogste getoonde id
- 12. De klantcontrole hangt af van de stamdata
- 13. Een geweigerde note bij opgeloste feedback valt stil
- 14. Het toetsblok voor de terugmigratie van 1199 draait niet meer
- 15. Het script heeft geen toets
- 16. De werkregels staan op meer plekken
- 17. `CLAUDE.md` is één bestand van 4012 regels in volgorde van toevoegen
- 18. `CLAUDE.md` en `docs/` bevatten namen en persoonsgegevens
- 19. Documenten verwijzen naar plannen buiten de repo
- 20. 48 van de 76 bestanden in `docs/` worden niet bij naam genoemd in `CLAUDE.md` of `AGENTS.md`
- 21. Het eigenaarschap van bestanden wordt nergens afgedwongen

## server (27)

Bron: [server/knelpunten.md](../../v1/modules/platform/server/knelpunten.md).

- 1. Eén bestand draagt alles
- 2. Routes van andere modules staan in `server.mjs`
- 3. De controle op de eigenaar komt uit een privémodule
- 4. De eigenaar staat hard in de code
- 5. Een nieuwe route moet in meerdere lijsten
- 6. De paden zonder bon zijn een losse lijst
- 7. De grens op de body is één regel met alle uitzonderingen
- 8. Elk statisch bestand vraagt een regel
- 9. De router kent één vorm van pad
- 10. Eén uitzondering staat in de router zelf
- 11. Een verzoek dat geen route vindt, weet niet waarom
- 12. De grens van drie mutaties is niet meegegroeid met de pool
- 13. Stand in het geheugen van één proces
- 14. De nette afsluiting loopt volgens het commentaar niet in productie
- 15. Migreren hoort bij elke start
- 16. Het opstartblok is niet getoetst
- 17. De achtergrondtaken staan niet bij hun module
- 18. Lokaal is de eigenaar
- 19. Geldrechten hangen aan één e-mailadres
- 20. Twee keuringen voor een e-mailadres
- 21. Oude adressen blijven open
- 22. `GET /api/audit` heeft geen scherm
- 23. Een taak kan alleen worden aangemaakt
- 24. `GET /api/lijsten` geeft alles in één keer
- 25. `GET /api/ik` leest veel vlaggen per aanroep
- 26. Windows en één machine
- 27. De naam loopt achter

## toetsen-en-poorten (19)

Bron: [toetsen-en-poorten/knelpunten.md](../../v1/modules/platform/toetsen-en-poorten/knelpunten.md).

- 1. De toetsdatabase is aan Windows gebonden
- 2. De hoofdtoets is één script van 3108 regels over veel modules
- 3. Het toetscluster heeft geen wachtwoord
- 4. De datumregel telt, hij vergelijkt niet
- 5. De nulmeting van de datums is groot
- 6. De SQL-poort kijkt naar de schrijfwijze
- 7. 204 bestaande invoegingen staan als toegestaan
- 8. Vastleggen kent geen rem
- 9. De ratel gaat niet vanzelf omlaag
- 10. De stappen staan in één regel van `package.json`
- 12. `npm run toets:keten` gaat om de runner heen
- 13. Zonder git is de commit leeg en de werkmap schoon
- 14. Het tijdenlog groeit
- 15. Het toetsslot leunt op het proces-id
- 16. Code van de server die alleen voor toetsen bestaat
- 17. Vier manieren om één tegelijk af te dwingen
- 18. De poorten toetsen zichzelf bij elke import
- 19. Namen en adressen in toetsgegevens en in een nulmeting
- 20. De regel voor terugdraaien is nog niet geraakt

## uitrol-en-bewaking (30)

Bron: [uitrol-en-bewaking/knelpunten.md](../../v1/modules/platform/uitrol-en-bewaking/knelpunten.md).

- 1. De uitrolmomenten staan alleen in de documentatie
- 2. Drie wegen om de server te herstarten, elk met eigen logica
- 3. Een herstart breekt af wat loopt
- 4. "Goed" is één keer een antwoord op health
- 5. De uitrol-controle ziet geen fouten bij het uitvoeren
- 6. Code en database gaan los van elkaar terug
- 7. Vaste waarden van één machine in de code
- 8. Het adres van de eigenaar staat op drie plekken
- 9. Alles hangt aan Windows
- 10. De wachter en zijn toets
- 11. De wachter meet het klantportaal, niet het portaal
- 12. Opruimen in de wachter hangt aan de mailteller
- 13. De mail van de wachter heeft dezelfde afhankelijkheden als wat hij bewaakt
- 14. De wachter sluit programma's geforceerd
- 15. Een droge ronde schrijft toch een meting
- 16. De back-up staat op de schijf van de database
- 17. De herstelproef dekt één bestand
- 18. De herstelproef vergelijkt met de database van nu
- 19. "Niet ingericht" telt als goed
- 20. Een fout van het codepakket is voor de taak onzichtbaar
- 21. `laatste.json` kent alleen de laatste poging
- 22. De grendel van de back-up geldt per proces
- 23. Dingen in het geheugen van het proces
- 24. `setup.mjs` geeft de rollen bij elke run een nieuw wachtwoord
- 25. De scripts in `scripts/` hebben geen slot
- 26. De map `scripts/` is geen onderwerp
- 27. De voordeur begrenst de body op 1 MB
- 28. Twee taken buiten de repo
- 29. De controle na het registreren van de taak gebruikt een andere route
- 30. Het terugzetcommando in het commentaar gebruikt de runtime-rol
