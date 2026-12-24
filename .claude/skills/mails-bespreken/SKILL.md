---
name: mails-bespreken
description: Loop de opgehaalde mails een voor een met Losseny door en bespreek ze tot elke mail een uitkomst heeft. Gebruik dit bij "laten we een voor een langs de mails gaan", "bespreek de mails", "volgende mail", "laten we beginnen bij <mail>", of na mails-ophalen als Losseny de mails wil afhandelen. Per mail eerst de inhoud vertellen, dan de feiten nakijken, per punt bespreken, een concept schrijven met schrijf-mail, het in Gmail zetten en pas na "ja verstuur" versturen, en alles vastleggen. Ophalen en vastleggen van de mailbox doet mails-ophalen; de tekst van een mail schrijven doet schrijf-mail.
---

# Mails bespreken

Volg `CLAUDE.md`. Gemaakt op 23 december 2026 op verzoek van Losseny (*"Had je al een skill gemaakt van de manier hoe we de mails bespreken??"*;
*"akkoord"*), op basis van hoe we op 17 december 2026 de mails van week 51 doorliepen (WBSO, 1Password, .NET, 4G-router, coding conventions).

## Wanneer

Na `mails-ophalen`: de mails liggen vast en er is een overzicht in `planning/mail-overzicht/`. Haal eerst opnieuw op als Losseny dat vraagt
(23 december 2026: *"voordat we verder gaan naar mijn volgende mail haal eerst mijn mails op"*).

## Per mail

Eén mail per keer. Volgorde: het dringendste eerst (termijn, iemand wacht), of de mail die Losseny noemt.

1. **Vertel wat er in de mail staat**, voordat je iets vraagt: van wie, aan wie, wanneer, waarom de mail er is, de inhoud per onderdeel en wat er
   precies gevraagd wordt, met de termijn. Ga er niet van uit dat Losseny de mail gelezen heeft. Losseny, 17 december 2026: *"Als we mails bespreken
   wil ik ook weten wat de mail inhoud en niet alleen wat mijn antwooden zijn"*. Hoort de mail bij een draad, vertel kort wat er eerder gezegd is.
2. **Zoek de feiten op** voordat je opties geeft, grondig: lees de hele bron (niet alleen een regel of een bestandsnaam) en de huidige stand (Losseny,
   23 december 2026: *"wel echt goed onderzoeken voordat je met dingen komt. dat is echt belangrijk"*). Bronnen: de code (bij eigen software), het portaal (`werk_lezen`, `mijn_werk`), eerdere mails en de dossiers
   in dzt-personal. Zeg wat je nakeek en wat je vond, met [gecontroleerd] of [onbekend]. Geen schattingen. Een oplossing uit een eerdere versie is
   geen bewijs dat het werkt.
3. **Kijk verder dan de vraag.** Losseny is techlead: stel ook voor wat hij zelf moet onderzoeken en welke taken hij verdeelt (wie, wat, wanneer),
   als dat nodig is. (*"ook wil ik niet alleen antwoorden op dingen die van me gevraagd worden. Ik wil als het nodig is ook zelf onderzoeken doen en taken verdelen. Ik ben techlead dus de mails moeten dat ook zo uitstralen"*.)
4. **Bespreek per punt.** Zet de vragen uit de mail genummerd onder elkaar, met per punt wat je vond en een voorstel. Laat Losseny kiezen. Blijft een
   punt oppervlakkig, ga dan een laag dieper voordat je schrijft (17 december 2026: *"nog best oppervlakkig... een laagje dieper"*). Bij een vraag
   als "wat houdt het in?" eerst uitleggen, dan pas verder.
5. **Bepaal de uitkomst** (zie `mails-ophalen`): reageren, taak voor later of geen actie. Wat Losseny tussen ons wil houden (*"Dit is ons en niet in
   de mail"*) wordt een taak in dzt-personal, niet een zin in de mail. Een taak voor later: in `planning/prioriteiten.md` (skill `prioriteiten`), met
   wat er eerst nodig is.
6. **Concept schrijven** met skill `schrijf-mail`, pas als de punten besproken zijn. Als bestand in dzt-personal naast de vastgelegde mail, met de kop
   (versie, aan wie, thread-id, de opmerkingen van Losseny per versie letterlijk). Laat de tekst zien als gewone tekst, met daaronder altijd een
   genummerde lijst "Wat ik voor je heb ingevuld": keuzes, aannames, beloftes en zinnen die concreter kunnen (Losseny, 23 december 2026:
   *"Voortaan altijd dit soort feedback vragen doe om de mail meer aan te scherpen en concreter te maken en meer mij eigen te maken"*).
7. **Verbeteren.** Elke opmerking over toon of opbouw komt als regel in `schrijf-mail`, met datum en de woorden van Losseny. Nieuwe versie, opnieuw
   laten zien.
8. **Vlak voor het versturen de mail opnieuw ophalen** (inbox en de draad): misschien is er al een antwoord of nieuwe informatie over deze mail.
   Is er iets nieuws, vertel het en pas het concept aan voordat je verstuurt. (Losseny, 23 december 2026: *"extra regel altijd mail ophalen voordat
   je verstuurd, want misschien is het al een antwoord of meer info op de huidige mail die we aan het versturen zijn"*.)
   **In Gmail zetten** als concept (`create_draft`, met `replyToMessageId` bij een antwoord) na akkoord op de tekst. **Versturen alleen na een
   uitdrukkelijk "ja verstuur"** of gelijke woorden van Losseny voor deze mail. Akkoord op een vorige mail geldt niet voor de volgende.
9. **Vastleggen:** het verstuurde antwoord in hetzelfde bestand als de mail of in het concept-bestand (stand: verstuurd, tijd), de taken die eruit
   komen, en de uitkomst in het mailoverzicht. In Gmail: label **Vastgelegd** op de draad en, als er niets meer openstaat, op gelezen
   (zie `mails-ophalen` stap 7). Daarna de controles uit `CLAUDE.md` en een commit.
10. **Door naar de volgende mail.** Noem welke het is en waarom die nu komt.

## Regels

- Niets versturen, niets in het portaal wijzigen en niets verwijderen zonder akkoord voor precies die handeling.
- Vraag aan het eind van elk antwoord één ding, in gewone woorden, in een eigen alinea.
- Klopt iets niet wat je eerder zei, zeg het meteen en verbeter het.

## Logboek

- **23 december 2026** (Losseny vroeg; Claude schreef): eerste versie.
- **23 december 2026** (Losseny): stap 3 (verder kijken dan de vraag, als techlead) en stap 8 (vlak voor het versturen de mail opnieuw ophalen).
- **23 december 2026** (Losseny): stap 2 aangescherpt: grondig onderzoeken voordat je met iets komt.
- **24 december 2026** (besluit Losseny: *"met label vastgelegd"*): stap 9, label Vastgelegd en op gelezen zetten in Gmail.
