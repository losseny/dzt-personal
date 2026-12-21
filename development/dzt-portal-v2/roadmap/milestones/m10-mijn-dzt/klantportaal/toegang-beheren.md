# Feature: Toegang tot Mijn DZT beheren

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar ziet wie er in Mijn DZT mag, geeft toegang, trekt die in, meldt een klantcontact overal af en stuurt een eenmalige link of uitnodiging. Op de server kan hij de login beheren en een democlant met een proefserver neerzetten.

## Vervangt uit v1

- KPO-26 - Wie mag erin: de lijst van klantaccounts
- KPO-27 - Iemand toegang geven
- KPO-28 - Toegang intrekken
- KPO-29 - Een klantcontact overal afmelden
- KPO-30 - Een eenmalige link maken (uitnodigen of herstellen)
- KPO-31 - Uitnodigen per mail
- KPO-32 - De login beheren op de opdrachtregel
- KPO-33 - De democlant en de proefserver

## Stand in v1

De routes staan aan zonder flag; uitnodigen per mail staat achter `klantlogin.mail` (false). Beheer op de opdrachtregel en de democlant zijn scripts.

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 1: Toegang opnieuw geven zet een account op slot niet weer aan`
- `knelpunt 4: Beheerroutes zonder de flag van het portaal`
- `knelpunt 14: Namen en adressen hard in de code`

## Hangt af van

De klantlogin; Klanten (de klantkaart in Command); de mail via de relay.

## Open vragen

Het beheer van de toegang gebeurt in v1 door het team in Command en de instellingen. De afbakening zet de module in Mijn DZT; in welk portaal het beheer in v2 staat, is niet besloten.
