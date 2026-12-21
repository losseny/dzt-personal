# Knelpunten van v1: Uren en reizen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Gemaakt met `v1/scripts/knelpunten.py`.

**Hoort bij:** [knelpunten-v1.md](knelpunten-v1.md).

Waarnemingen uit de ontleding van v1, zonder oplossing. Per knelpunt alleen de titel; de beschrijving met vindplaatsen staat in het bestand van de module.

## declaraties (15)

Bron: [declaraties/knelpunten.md](../../v1/modules/uren-en-reizen/declaraties/knelpunten.md).

- 1. De server houdt een datum in de toekomst niet tegen
- 2. Drie schermen leveren een bon in met verschillende mogelijkheden
- 3. Kosten toevoegen werkt niet op de hosts van Werk
- 4. Elke opslag van een bon koppelt alle open Amex-posten opnieuw
- 5. Een bundelrij die op `bezig` of `onbekend` blijft staan, gaat nooit vanzelf verder
- 6. Een mislukte dagmail komt pas de volgende dag terug
- 7. Een concept zonder actie houdt de bundel van de maand tegen
- 8. Afgewezen staat in de database als stand, niet als einde
- 9. De eigenaar wordt op twee manieren herkend
- 10. Wie de bonnen van een ander leest, ziet ook de bestanden
- 11. `standTekst` wordt nergens gebruikt
- 12. De lijsten van soorten staan op vijf plekken
- 13. Weghalen kent geen `row_version`
- 14. De beginwaarde van de schakelaar is aan, met adressen in de migratie
- 15. Het bonbestand staat in de rij zelf

## harvest-en-overstap (13)

Bron: [harvest-en-overstap/knelpunten.md](../../v1/modules/uren-en-reizen/harvest-en-overstap/knelpunten.md).

- 1. Eén fout breekt de hele import
- 2. De facturen zonder transactie
- 3. Overgeslagen zonder reden
- 4. Wat in Harvest verdwijnt, blijft hier
- 5. De import overschrijft velden van een uur die in het portaal kunnen veranderen
- 6. De ingangsdatum van een tarief is de aanmaakdatum van het project
- 7. Rechten en scherm lopen uiteen
- 8. Vaste datums en vaste paden in de code
- 9. Een e-mailadres hard in de code
- 10. De ronde hangt aan de sleutel bij de start
- 11. Het archief leeg is een fout
- 12. Twee manieren om het hoogste nummer te bepalen
- 13. Het afkoppelen is niet getoetst

## payroll (12)

Bron: [payroll/knelpunten.md](../../v1/modules/uren-en-reizen/payroll/knelpunten.md).

- 1. Wie meetelt staat hard in de code
- 2. Training en school herkend op naam en tekst
- 3. Na het voorstel geen bijwerking
- 4. Uren tellen mee zonder goedkeuring
- 5. De waarschuwing kan mee naar de ontvanger
- 6. Eén poging, geen melding
- 7. Gmail hangt aan de maandronde
- 8. Halve ronde en dezelfde sleutel
- 9. Km met en zonder vergoeding door elkaar
- 10. `bron = 'ai'` op een regel
- 11. De waarschuwing zonder nieuwe revisie
- 12. Commentaar en code lopen uiteen

## ritten-en-reiskosten (20)

Bron: [ritten-en-reiskosten/knelpunten.md](../../v1/modules/uren-en-reizen/ritten-en-reiskosten/knelpunten.md).

- 1. Een rit kan op drie manieren ontstaan, met verschillende regels
- 2. Een rit bewaart niet waar hij begon of hoe de km zijn bepaald
- 3. Cache en daglimiet van de routeberekening staan in het geheugen
- 4. Ritten nalopen kan de daglimiet opmaken
- 5. Terug is heen bij hetzelfde eindpunt
- 6. "Zonder tarief" wordt op twee manieren geteld
- 7. Te vergoeden in het overzicht is niet wat de export betaalt
- 8. Reiskosten tellen ritten uit open weken
- 9. Kosten van een huurauto naast de km tellen niet in de reiskosten
- 10. Herkenning op vaste tekst in mail
- 11. Elke ronde leest de mail van 120 dagen opnieuw
- 12. De boeking hoort bij de eerste redacteur van de mailbox
- 13. Namen en gegevens in de code
- 14. Dezelfde lijsten op drie plekken
- 15. Weghalen zonder versie
- 16. Code die alleen via doorgestuurde schermen bereikbaar is
- 17. Amex-rechten in de migratie worden niet gebruikt
- 18. Tarieven alleen voor de eigenaar, lezen voor meer mensen
- 19. De stagiair en de routeberekening
- 20. Een reis kan blijven hangen

## uren (18)

Bron: [uren/knelpunten.md](../../v1/modules/uren-en-reizen/uren/knelpunten.md).

- 1. Twee schermen met verschillende mogelijkheden voor hetzelfde uur
- 2. Aanpassen in de Uren-app is wissen plus opnieuw schrijven
- 3. Al geboekt wordt herkend aan tekst
- 4. De tijd van een uur staat in de notitie
- 5. De rit hangt met een tekstsleutel aan het uur
- 6. Namen en gegevens in de code
- 7. Twee automaten voor hetzelfde doel
- 8. Code achter een vlag die uit begint, met open punten
- 9. Staat in het geheugen van het proces
- 10. De rol stagiair op `app.dztechnologies.dev`
- 11. Zeg het laat stukken stil vallen
- 12. Dezelfde regel op meerdere plekken
- 13. Twee offline-mechanismen met verschillende regels
- 14. Twee totalen voor een week
- 15. Een regel zonder tarief bij goedkeuren
- 16. De herinnering probeert het één keer
- 17. Een tabel zonder gebruik in de gelezen code
- 18. De reisvraag met Ja legt één uur vast

## uren-mcp (19)

Bron: [uren-mcp/knelpunten.md](../../v1/modules/uren-en-reizen/uren-mcp/knelpunten.md).

- 1. `dashboard_lezen` verwijst naar een naam buiten zijn bereik
- 2. `dashboard_lezen` slaat de keuring van de groep over
- 3. Twee daglimieten die elkaar niet zien
- 4. De naam uren dekt de lading niet meer
- 5. Eén bestand voor tien domeinen
- 6. De telling van verzoeken staat in het geheugen van één proces
- 7. Per verzoek een nieuwe server met alle tools
- 8. Herhaalbaarheid is optioneel en niet overal mogelijk
- 9. `taak_bijwerken` zonder `row_version` overschrijft
- 10. Twee gelijke uren op één dag kunnen niet via Claude
- 11. `feedback_geven` schrijft buiten de transactie van de audit
- 12. Hosts, adressen en namen staan hard in het bestand
- 13. De eigenaar wordt op twee plekken bepaald
- 14. Vaste daggrenzen naast de tabel
- 15. Keuringen op rollen die de kring al uitsluit
- 16. De instructie noemt tools die de gebruiker niet heeft
- 17. De kennisbank wordt per aanroep helemaal opgehaald
- 18. Beschrijvingen zijn de enige plek voor sommige regels
- 20. Uren-tools staan altijd in de lijst

## verlof (15)

Bron: [verlof/knelpunten.md](../../v1/modules/uren-en-reizen/verlof/knelpunten.md).

- 1. Een dag is een vijfde van de werkweek
- 2. Vrije uren van het saldo tellen als verlof in de overwerkweek
- 3. Geen grens aan vakantie tegen het recht
- 4. Geen controle op overlap
- 5. Een beslissing is definitief
- 6. De geschreven uren zijn een ruwe som
- 7. Overwerk in een lopende week
- 8. Saldo bij gelijktijdig goedkeuren
- 9. Het teamoverzicht leest alles
- 10. Overwerk ouder dan acht weken
- 11. De eigenaar zonder HR-map
- 12. Het scherm staat in het bestand van een andere module
- 13. Namen en adressen in de code
- 14. Halve dag op een vaste tijd
- 15. Grens van het verlofrecht verschilt tussen scherm en server
