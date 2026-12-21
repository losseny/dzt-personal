# Knelpunten van v1: Command, Kantoor en assistent

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `v1/scripts/knelpunten.py`.

**Hoort bij:** [knelpunten-v1.md](knelpunten-v1.md).

Waarnemingen uit de ontleding van v1, zonder oplossing. Per knelpunt alleen de titel; de beschrijving met vindplaatsen staat in het bestand van de module.

## assistent-en-gesprek (15)

Bron: [assistent-en-gesprek/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/knelpunten.md).

- 1. Tools op afstand die altijd 404 krijgen
- 2. Weghalen zonder de woorden waar de guard op let
- 3. Veel staat alleen in het geheugen van het proces
- 4. De assistent-API antwoordt alleen met demo-fixtures
- 5. De bloklijst staat op vijf plekken
- 6. De privé-toets is samengesteld uit drie andere modules
- 7. Namen en adressen hard in de code
- 8. Het id van de AI-vraag wordt geraden als de laatste
- 9. Een route zonder scherm
- 10. Twee versies van Vraag DZT
- 11. Bedrijfsregels in een toolbeschrijving
- 12. Dezelfde instructie en grenzen op twee plekken
- 13. Een bekende beperking in de padkeuring
- 14. De agenda in de briefing volgt een andere privégrens dan Chief
- 15. Het beheerscript laat geen spoor na

## command (15)

Bron: [command/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/command/knelpunten.md).

- 1. Eén bestand voor bijna alle schermen
- 2. De eigenaar herkend aan een vast e-mailadres
- 3. Twee toetsen voor "eigenaar"
- 4. Namen in de code
- 5. Drie lijsten van schermen
- 6. Twee termijnen voor dezelfde kopie
- 7. Offline alleen op app., terwijl app. naar het portaal doorstuurt
- 8. Code die niet meer in beeld komt
- 9. Oude namen
- 10. Een toets die de vorm toetst, niet de inhoud
- 11. Staat in het geheugen
- 12. Uitloggen alleen met een eigen Google-sessie
- 13. Het startscherm hangt aan veel bronnen van andere modules
- 14. `werklijst-toets.mjs` staat in de hoofdmap bij Command, maar toetst `mailweergave.js`
- 15. Het manifest start op `/`, ook voor Command op het portaal

## kantoor-hulp (17)

Bron: [kantoor-hulp/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/knelpunten.md).

- 1. Pushes die worden aangeboden maar nooit gaan
- 2. Een stand die gelezen wordt maar nergens geschreven
- 3. Een afhandeling zonder bekende bron
- 4. De koppeling hangt aan tekst
- 5. Prijs of antwoord op één patroon
- 6. Werkdagen zonder feestdagen
- 7. De calculator kent geen stille uren
- 8. Leveranciersnamen buiten het recht op tarieven
- 9. Het dossier van één offerte ongeacht de status
- 10. Namen en adressen in de code
- 11. De oude knop van de Uren-app is niet idempotent
- 12. De check-in kent zijn venster alleen op het scherm
- 13. Screenshot zonder scherm
- 14. Het weekrapport rekent over de laatste honderd rijen
- 15. De indeling probeert één keer
- 16. De uitrol uit feedback raakt productie direct
- 17. Een grens die alleen in commentaar staat

## kantoor-motor (15)

Bron: [kantoor-motor/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/kantoor-motor/knelpunten.md).

- 1. Eén module met veel rollen
- 2. Staat in het geheugen van het proces
- 3. Lijsten van collega's verschillen per plek
- 4. Namen, adressen en domeinen hard in de code
- 5. Linear-namen voor Service-tickets
- 6. Code die niet draait
- 7. De daglimiet telt niet alles
- 8. Kopie op het toestel
- 9. De zaak in `kantoor_bericht.over` staat onder een vaste lijst voorvoegsels
- 10. Woordenlijsten als slot
- 11. Uitkomst in Gmail voor de commit
- 12. De stemcache groeit
- 13. Een tip wordt per dag één keer geprobeerd
- 14. De lijst van leveranciers staat in `kantoor/`
- 15. Een bericht in het gesprek buiten de route om

## notion-archief (9)

Bron: [notion-archief/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/notion-archief/knelpunten.md).

- 1. Een onvolledige pagina blijft onvolledig
- 2. Wat uit Notion verdwijnt, blijft in het archief
- 3. Een bestand dat steeds mislukt, laat de pagina elke ronde opnieuw lezen
- 4. Bestanden staan als bytes in de database
- 5. De hele zoeklijst staat eerst in het geheugen
- 6. Geen vaste ronde
- 7. Alles of niets bij de rechten
- 8. De toets van de terugmigratie draait niet
- 9. Imports hangen aan vaste id's en veldnamen uit Notion

## notities (15)

Bron: [notities/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/notities/knelpunten.md).

- 1. Code en scherm voor onderdelen die niet meer draaien
- 2. Twee rondes met dezelfde kolommen
- 3. Lege mailregel zonder vervolg
- 4. Kolommen en standen zonder gebruik
- 5. De eigenaar en het team herkend aan e-mail en voornaam
- 6. Ontdubbelen op tekst
- 7. De controle op een mail aan een derde is woordgebaseerd
- 8. Iedereen met het recht kan een gedeelde notitie weghalen of terugzetten
- 9. Een andere klant zonder audit
- 10. Besluit op een dossierregel los van de bron
- 11. Drie schermen voor dezelfde notitie met verschillende mogelijkheden
- 12. Lijsten met een plafond zonder vervolg
- 13. Twee integratienamen voor Notion
- 14. Een bestand op de verkeerde plek
- 15. Ongebruikte imports in de server

## regels-en-ketens (16)

Bron: [regels-en-ketens/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/regels-en-ketens/knelpunten.md).

- 1. De ketens staan in de vorm van Notion
- 2. De flag `ketens.postgres` wordt op twee plekken op een ander moment gelezen
- 3. Staat in het geheugen van het proces
- 4. Dezelfde database-id op twee plekken
- 5. Namen en adressen hard in de code
- 6. De soort stap wordt herkend aan woorden in de naam
- 7. Een signaal bestaat als rij zonder dat een mens het ziet als de flag uit staat
- 8. Eén ongeldige trigger kon de hele ronde stoppen
- 9. De rondes schrijven niet allemaal even voorzichtig
- 10. Hooguit vijf per ronde zonder volgorde
- 11. Te bevestigen hangt aan mailgedrag
- 12. Het scherm Ketens bestaat nog maar wordt doorgestuurd
- 13. Een gepauzeerde keten kan worden afgerond
- 14. Twee poorten met een andere foutcode
- 15. De signalen zijn alleen voor de eigenaar en de lezer controleert dat zelf niet
- 16. Todo's en ketens in één bestand

## vandaag-en-dag (21)

Bron: [vandaag-en-dag/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/knelpunten.md).

- 1. Alles voor één persoon
- 2. Namen, adressen en domeinen in de code
- 3. Herkenning met woordenlijsten
- 4. Veel staat in het geheugen van het proces
- 5. Een kring tussen Open, het Kantoor en de dag
- 6. Schermen die weg zijn of worden, staan nog in de code
- 7. Klaargezet nummert op plek
- 8. Herhaalmail: Klaar sluit alleen de nieuwste
- 9. Wat Chief vandaag deed telt `mail_actie` zonder eigenaar
- 10. Het dashboard leest de stand als tekst
- 11. Twee foutcodes voor hetzelfde slot
- 12. Ongefilterd bij een leesfout
- 13. De to-do-opslag heet `notion`
- 14. Een raming als grens
- 15. `agenda.mjs` doet meer dan agenda
- 16. Het meldingenscript meldt een wijziging zonder die na te kijken
- 17. De schakelaars van deze module en van Fit in één script, buiten de app
- 18. `stand` toont alle pushrijen van vandaag
- 19. Commentaar midden in een aanroep in `jedag.js`
- 20. Code van `jedag.js` die niet in beeld komt
- 21. Namen hard in `jedag.js`

## werknemers-en-locatie (16)

Bron: [werknemers-en-locatie/knelpunten.md](../../v1/modules/command-kantoor-en-assistent/werknemers-en-locatie/knelpunten.md).

- 1. Twee ongelijke onderdelen in één module
- 2. Alles is van één persoon
- 3. De remmen staan in het geheugen
- 4. Het bord rekent met twee dagen
- 5. De achtergrondcollega's hangen aan de tekst van het log
- 6. Wacht hangt aan de tekst van Claude Code
- 7. Het bord toont hooguit 100 sessies
- 8. Ingetrokken werkplek, sessies blijven
- 9. Het bord en de chip kijken anders naar een lokale identiteit
- 10. Een gemist seintje laat een verkeerde stand staan
- 11. De herinnering probeert het één keer
- 12. De herinnering werkt ook in de schaduw
- 13. Drie schakelaars voor de herinnering
- 14. Intrekken van een toestel wist de stand van elk toestel
- 15. Het scherm Werknemers staat in een bestand van een andere module
- 16. De rust is een regel van werktijd uit een ander domein
