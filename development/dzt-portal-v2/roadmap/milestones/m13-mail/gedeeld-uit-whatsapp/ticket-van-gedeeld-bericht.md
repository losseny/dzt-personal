# Feature: Een ticket maken van een gedeeld bericht

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Gedeeld uit WhatsApp](../../../../v1/modules/mail-en-communicatie/gedeeld-uit-whatsapp/gedeeld-uit-whatsapp.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Het model maakt van een gedeeld bericht een ticketvoorstel: titel, klant, omschrijving, prioriteit en waarom. De eigenaar ziet de berichten in de lijst Gedeeld uit WhatsApp en met een kaartje bovenaan Mijn werk. Hij past het voorstel aan en maakt het ticket, legt het bericht weg of laat opnieuw voorstellen.

## Vervangt uit v1

- DEL-04 - Het model maakt een ticketvoorstel (de ronde `deel`)
- DEL-05 - Herstel na een herstart
- DEL-06 - De lijst Gedeeld uit WhatsApp
- DEL-07 - Het kaartje bovenaan Mijn werk
- DEL-08 - Maak ticket
- DEL-09 - Een bericht wegleggen
- DEL-10 - Opnieuw laten voorstellen

## Stand in v1

Alles staat aan; Maak ticket alleen als de schakelaars `werk` en `werk.schrijver` aan staan.

## Wat anders moet dan in v1

- De afbakening besloot op 21 december 2026: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 1: Opnieuw wekt de ronde niet
- knelpunt 2: Opnieuw schrijft geen audit
- knelpunt 3: Opnieuw tijdens een lopende ronde
- knelpunt 6: Scherm en route hebben een andere toegang
- knelpunt 7: Namen in de code
- knelpunt 8: Alle actieve klanten gaan naar het model
- knelpunt 9: Geen opruiming
- knelpunt 10: Wat buiten de lijst valt, is niet te zien
- knelpunt 11: Maak ticket hangt af van schakelaars van een andere module
- knelpunt 13: Het formulier gaat verloren bij herladen
- knelpunt 14: `zaak` is waar tenzij het model letterlijk `false` geeft

## Hangt af van

Een bericht uit WhatsApp naar het portaal delen (deze module); Service voor het maken van een ticket; de Werk-app voor de lijst en het kaartje; de AI-aanroep.

## Open vragen

Wie in v2 de gedeelde berichten ziet en er een ticket van maakt: alleen de eigenaar zoals in v1, of ook het team.
