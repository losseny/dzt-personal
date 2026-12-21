# Opbouw: de regels die in de code template moeten

> **Status:** besloten (Losseny, 21 december 2026: *"akkoord"* op het voorstel van Claude)
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [opbouw.md](opbouw.md), stap 5 van het plan van aanpak.

**Waarom dit bestand bestaat:** stap 4 (ontwerpregels per thema) is als losse stap vervallen; de regels komen bij het oppakken van
het werk ([../roadmap.md](../roadmap.md)). Een paar regels bepalen de opbouw zelf en moeten daarom al in de template zitten. Dit zijn
ze, elk met het thema uit de knelpunten van v1 waar hij uit volgt ([../knelpunten-v1/themas.md](../knelpunten-v1/themas.md)).

| # | Regel | Thema in v1 (knelpunten) | Hoe de template het afdwingt |
|---|---|---|---|
| 1 | Een regel, lijst of telling staat op één plek; het scherm vraagt hem op | Dezelfde regel, lijst of telling op meer plekken (80) | De regels staan in het domein; de voorkant maakt haar aanroepen uit de beschrijving van de API |
| 2 | Wie wat mag staat op één plek en hangt aan een rol, nooit aan een naam of e-mailadres | Rechten, toegang en privacy (73); de eigenaar en één persoon als uitgangspunt (22) | Eén laag voor rechten waar elke handeling langs gaat |
| 3 | Een module gebruikt een andere alleen via haar services | Opbouw: grote bestanden en verweven modules (72) | Een toets die de bouw laat falen bij een verboden verwijzing |
| 4 | Geen naam, adres of id in de code | Vaste namen, adressen en waarden in de code (70) | Instellingen komen uit de configuratie of de database |
| 5 | Herkennen op een sleutel, niet op tekst | Herkennen op tekst, naam of plek (59) | De basis van een entiteit heeft een vaste sleutel |
| 6 | Een fout is zichtbaar en heeft een code | Fouten: één poging, stil wegvallen, blijven hangen (49) | Eén vorm voor fouten, van het domein tot het scherm |
| 7 | Niets wat een herstart moet overleven staat alleen in het geheugen | Stand in het geheugen van het proces (39) | De vaste vorm voor een achtergrondtaak bewaart zijn stand in de database |
| 8 | Elke wijziging laat een spoor na: wie, wat en wanneer | Geschiedenis en audit (33) | Op één plek bij het opslaan |
| 9 | De tijd komt van een klok die je in een toets kunt zetten | Toetsen (30) | Een klok in het gedeelde deel van het domein |
| 10 | Geld in hele centen, tijd in hele minuten | Rekenregels, tellingen en ontbrekende controles (61) | Waardeobjecten in het gedeelde deel van het domein |

De andere veertien thema's komen per feature aan bod, bij het oppakken van het werk.
