# Feature: Uren uit de eigen agenda

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker koppelt zijn Google-agenda en krijgt voorstellen voor uren met project en taak, die hij overneemt, aanpast of wegveegt. Per medewerker kan de agenda ook vanzelf worden overgenomen; voor de eigenaar schrijft de assistent zekere uren zelf. Medewerker; de eigenaar.

## Vervangt uit v1

- URN-17 - De eigen Google-agenda koppelen en ontkoppelen
- URN-18 - Agendasuggesties lezen
- URN-19 - Project- en taakvoorstel bij een titel
- URN-20 - Agenda overnemen op eigen klik
- URN-21 - Agenda automatisch overnemen per medewerker
- URN-22 - Urenvoorstellen per dag of periode
- URN-23 - Een voorstel wegvegen
- URN-25 - De assistent schrijft zekere uren voor de eigenaar
- URN-31 - Ja, Aanpassen of Nee op een voorstel in de Uren-app

## Stand in v1

Koppelen, voorstellen en overnemen staan aan; de schermen in Command voor suggesties en overnemen zijn doorgestuurd. De reisvraag in de voorstellen staat achter een flag. De assistent die zekere uren schrijft draait in de schaduw (flag `uren.automatisch` uit).

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 3: Al geboekt wordt herkend aan tekst
- knelpunt 6: Namen en gegevens in de code
- knelpunt 7: Twee automaten voor hetzelfde doel
- knelpunt 9: Staat in het geheugen van het proces

## Hangt af van

De Google-koppeling per medewerker. Uren vastleggen (deze milestone).

## Open vragen

Geen.
