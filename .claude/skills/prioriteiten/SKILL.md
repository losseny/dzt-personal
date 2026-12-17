---
name: prioriteiten
description: Zet alle taken van Losseny op prioriteit in één lijst met tabellen, met per taak wat er eerst nodig is om te kunnen beginnen. Gebruik dit bij "zet mijn taken op prio", "wat moet ik eerst doen", "waar kan ik nu aan beginnen", "wat houdt deze taak tegen", "werk mijn prioriteiten bij", of als er een nieuwe taak bij komt die een plek moet krijgen. Werkt planning/prioriteiten.md bij. Alleen een overzicht van wat openstaat doet wat-staat-open; een week indelen per dag doet weekplanning.
---

# Prioriteiten

Volg `CLAUDE.md`. Het bestand is [planning/prioriteiten.md](../../../planning/prioriteiten.md). Opgesteld op 17 december 2026, op verzoek van Losseny.

## De regels

1. **Neryx gaat altijd voor** (Losseny, 17 december 2026: *"neryx taken hebben sws prio"*). Ander werk komt er alleen tussen met een harde termijn of als iemand erop wacht.
2. **PRIO 1** = Neryx. **PRIO 2** = ander werk met een datum. **PRIO 3** = de rest.
3. **Binnen elke prio dezelfde algemene bakken**, in deze volgorde. Geen specifieke labels (*"ik wil wat elgemere labels. Deze zijn nog te specifiek"*).

   | Bak | Wat hoort erin |
   |---|---|
   | Beheer | draaiend en veilig houden: server, database, back-up, toegang |
   | Klanten | alles bij of voor een klant: storing, installatie, onderhoud |
   | Ontwikkeling | bouwen, verbeteren, testen van eigen software |
   | Onderzoek | eerst uitzoeken voordat er iets gebouwd of besloten wordt |
   | Organisatie | WBSO, stage, overleg, opleiding, administratie |

4. **Binnen een bak:** eerst wat kan uitvallen of onveilig is, dan een datum die voorbij of dichtbij is, dan wat andere taken losmaakt, dan de rest.
5. Een klant **zonder contract**: eerst afstemmen met Dennie. Zet dat bij "Eerst nodig".

## De tabel

`| Nr | Taak | Wanneer | Eerst nodig | Start |`

- **Taak:** sleutel (PRO- of SER-) vet, dan in gewone taal wat er moet gebeuren. **Alles uitschrijven**: geen taken samenvoegen en niets weglaten dat in de vorige versie stond
  (Losseny: *"helemaal uitschrijven en je hebt eruit gehaald dat bij de vorige was"*).
- **Wanneer:** alleen een datum die ergens staat. Geen datum: leeg laten, niet invullen.
- **Eerst nodig:** wat klaar moet zijn om te beginnen: een andere taak ("nr 25"), een besluit, toegang, een persoon of spullen. Haal het uit de **omschrijving van de taak**
  (`project_taken` geeft die voor een heel project tegelijk, `werk_lezen` per ticket), de code of de mail. Niet raden: "Niets gevonden" of "nakijken".
- **Start:** ja, nee of nakijken.

## Werkwijze

1. **Verzamelen** met de bronnen van `wat-staat-open`. Vergelijk met de vorige versie: wat is nieuw, klaar of verdwenen?
2. **Omschrijvingen lezen** van nieuwe en gewijzigde taken. Let op "samen met", "pas na akkoord", "wacht op" en "geen servicecontract".
3. **Indelen** volgens de regels. Controleer elke "nr" in "Eerst nodig" na het hernummeren.
4. **Onderaan:** "Wacht op een ander", "Waarschijnlijk klaar, te bevestigen" en "Wat maakt het meeste los". Vink niets af zonder akkoord.
5. **Tellen:** het aantal punten moet kloppen met de vorige versie, plus nieuw, min klaar. Noem het verschil.
6. **Laten zien** als tabellen in het antwoord, met de wijzigingen bovenaan. Verandert Losseny iets, pas de lijst aan. Is het een regel, zet die dan hierboven met zijn woorden en datum.
7. **Vastleggen** met een logboekregel, `python3 -I scripts/ticket-index.py`, de controles uit `CLAUDE.md` §10 en een commit. Het portaal niet wijzigen zonder dat Losseny dat vraagt.

`weekplanning` neemt de bovenste taken met "Start: ja" uit deze lijst.

## Logboek

- **17 december 2026** (Losseny gaf de regels, labels en de kolom voor afhankelijkheden; Claude schreef): eerste versie.
