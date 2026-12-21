# Feature: De reis bij een klantuur

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker legt bij een klantuur vast hoe hij reisde en krijgt het reisuur erbij. Hij beantwoordt achteraf de reisvraag van de dag of uit de agenda en legt het adres van een plek vast. Medewerker met eigen ritten.

## Vervangt uit v1

- URN-24 - De reisvraag uit de agenda (achter een vlag)
- URN-34 - De reisrij: soort reis en reisuur bij een klantuur (achter een vlag)
- URN-35 - De reisvraag achteraf op de dag
- URN-36 - Het adres van een plek vastleggen

## Stand in v1

Alles staat achter een flag die uit staat: `uren.reisvraag` voor de reisvraag uit de agenda en `uren.reisrij` voor de reisrij, de reisvraag achteraf en het adres van een plek.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- De afbakening zet Ritten en reiskosten in Milestone 8 en noemt dat die module aan Uren hangt via het reisuur bij een klantuur.
- knelpunt 5: De rit hangt met een tekstsleutel aan het uur
- knelpunt 6: Namen en gegevens in de code
- knelpunt 8: Code achter een vlag die uit begint, met open punten
- knelpunt 18: De reisvraag met Ja legt één uur vast

## Hangt af van

Ritten en reiskosten (Milestone 8): de rit, het vertrekadres en de routeberekening.

## Open vragen

Komt deze feature in Milestone 3 of samen met Ritten en reiskosten in Milestone 8? In v1 staat alles achter een flag die uit staat.
