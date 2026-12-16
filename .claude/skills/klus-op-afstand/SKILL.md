---
name: klus-op-afstand
description: Plan en begeleid een technische klus bij een klant op afstand, zoals een update, installatie of verhuizing van een server, Paxton Net2, Entry of Milestone. Gebruik dit bij "ik wil de klus bij <klant> oppakken", "maak een plan voor de update", "hebben we genoeg info om dit te doen", "wat is de volgende stap" tijdens de uitvoering, en bij het afronden met nameting, rapport en ticket. Gebaseerd op de Net2-klus bij de MY Sherpa.
---

# Klus op afstand

Volg altijd `CLAUDE.md`. Voorbeeld van begin tot eind: `klanten/my-sherpa/my-sherpa.md` (december 2026).

## Waar het komt te staan

`klanten/<klant>/<klus>/`: `opdracht.md`, `verkenning.md`, `plan-<onderwerp>.md`. Wordt een plan vervangen, verplaats het dan naar
`eerdere-plannen/JJJJ-MM-DD-<naam>.md` en maak een nieuw bestand. Er is per onderwerp **één geldend plan**; het hoofdbestand wijst het
aan. Wat er gebeurde komt in `logboek.md`.

## 1. Begrijpen

- Wat wordt er echt gevraagd, door wie, en wat mag niet misgaan? Lees ook het ticket en de kennisbank (`kennis_zoeken`).
- Is er al een werkinstructie in `intern/tools/<tool>/`? Begin daar. Voor Paxton:
  `intern/tools/paxton/werkinstructie-net2-bijwerken-en-verhuizen.md` en `intern/tools/paxton/werkinstructie-entry-firmware-bijwerken.md`.
- Wat onbekend is, wordt een vraag met een eigenaar (klant, Dennie, leverancier).

## 2. Verkennen (alleen kijken)

Versies en buildnummers, netwerk, koppelingen met andere systemen, licentie, back-up. Leg een **nulmeting** vast: dezelfde controle
die je na afloop herhaalt.

## 3. Plan

- Begin met `_sjablonen/plan.md`; houd de **Status** bovenaan bij, ook tijdens de uitvoering.
- Fasen met genummerde stappen: `| Stap | Wat je doet | Klaar als |`.
- Daarnaast: voorwaarden om te beginnen, terugvallen per fase (en vanaf welke stap dat niet meer kan), risico's, wie er bij de klant
  aanwezig moet zijn.
- De back-up vlak vóór de eerste echte handeling, met een kopie buiten de machine. Geen ingrepen op vrijdagmiddag.
- Nooit zelf een duur invullen; onbekend is `[onbekend]`.
- Een plan is een *voorstel* tot Losseny het besluit.

## 4. Uitvoeren, stap voor stap

Begin elke stap, ook na een tussenvraag, met:

1. **Waar in het plan:** fase en stapnummer.
2. **Wat je gaat doen.**
3. **Wat je moet bereiken:** het "klaar als".

Daarna pas de handelingen. Eén stap per keer; wacht op de uitkomst. Loopt het anders dan verwacht: stoppen, uitzoeken, dan pas verder.

## 5. Vastleggen tijdens het werk

Een collega moet het met alleen de documentatie kunnen herhalen: exacte versies, volledige paden, programma en tabblad, welke knop,
wat je ziet als het goed is, wat misging en hoe het is opgelost. Foto's en schermafdrukken in
`klanten/<klant>/bronnen/JJJJ-MM-DD-<onderwerp>/`. Nooit wachtwoorden of codes, ook niet op een foto.

## 6. Afronden

- [ ] Nameting naast de nulmeting; getest met iemand ter plaatse
- [ ] Nieuwe back-up na de wijziging, ook buiten de machine
- [ ] Stand bovenaan het dossier, de acties en het logboek bijgewerkt
- [ ] Documentatie per apparaat in het portaal, zonder geheimen
- [ ] Kennisartikel en werkinstructie aangevuld (in `intern/tools/<tool>/`; nieuw: `_sjablonen/werkinstructie.md`)
- [ ] Rapport voor de klant als dat gevraagd is (`document_maken`); een opgelost punt niet als risico tonen
- [ ] Ticket: Gedaan / Status / Kennisbank; op klaar na akkoord van Losseny
- [ ] Dennie en de klant ingelicht (skill `schrijf-mail`); uren geschreven (skill `uren-van-de-dag`)
