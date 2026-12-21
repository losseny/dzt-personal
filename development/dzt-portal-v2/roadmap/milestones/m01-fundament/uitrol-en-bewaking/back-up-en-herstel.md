# Feature: Back-up en herstel

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [uitrol-en-bewaking](../../../../v1/modules/platform/uitrol-en-bewaking/uitrol-en-bewaking.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

De database krijgt op vaste momenten en op verzoek een back-up, met een versleutelde kopie en de code in Google Drive. Na het uitgeven van facturen volgt een lichte back-up. Een beheerder kan een bestand ontsleutelen, een herstelproef doen en de stand zien in Instellingen. De push naar GitHub wordt bewaakt.

## Vervangt uit v1

- UIT-12 - Back-up van de database op vaste momenten
- UIT-13 - Back-up op verzoek
- UIT-14 - Eigen lokale dumps van de privéschema's
- UIT-15 - Versleutelde kopie naar Google Drive
- UIT-16 - De code buiten de machine
- UIT-17 - Lichte factuurback-up na Uitgeven
- UIT-18 - Een versleuteld bestand ontsleutelen
- UIT-19 - Herstelproef in een wegwerpcluster
- UIT-20 - De stand van de back-up in Instellingen › Achtergrond
- UIT-21 - Bewaking van de GitHub-push

## Stand in v1

Staat aan in productie. De kopie naar Drive alleen met de wachtwoordzin en de aanmelding bij Drive, anders niet ingericht.

## Wat anders moet dan in v1

- Gaat mee, maar anders: starten, uitrollen, back-up en bewaking worden opnieuw ingericht voor de nieuwe techniek en voor on-prem (afbakening).
- knelpunt 16: De back-up staat op de schijf van de database
- knelpunt 17: De herstelproef dekt één bestand
- knelpunt 18: De herstelproef vergelijkt met de database van nu
- knelpunt 19: "Niet ingericht" telt als goed
- knelpunt 20: Een fout van het codepakket is voor de taak onzichtbaar
- knelpunt 21: `laatste.json` kent alleen de laatste poging
- knelpunt 22: De grendel van de back-up geldt per proces
- knelpunt 23: Dingen in het geheugen van het proces
- knelpunt 30: Het terugzetcommando in het commentaar gebruikt de runtime-rol

## Hangt af van

Bestanden in Google Drive en sleutels en toestemmingen vastleggen (geheimen-en-koppelingen).

## Open vragen

Geen.
