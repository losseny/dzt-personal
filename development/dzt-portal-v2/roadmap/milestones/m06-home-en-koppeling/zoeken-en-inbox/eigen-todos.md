# Feature: Eigen todo's

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Zoeken en inbox](../../../../v1/modules/schil-en-home/zoeken-en-inbox/zoeken-en-inbox.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een medewerker houdt een eigen lijst van todo's bij: lezen, toevoegen, wijzigen, afvinken, terugzetten en weghalen. Hij hangt een todo aan een project. Het paneel Mijn todo's staat op Home.

## Vervangt uit v1

- ZOE-31 - De eigen todo's lezen
- ZOE-32 - Een todo toevoegen
- ZOE-33 - Een todo wijzigen, afvinken en terugzetten
- ZOE-34 - Een todo weghalen
- ZOE-35 - Een todo aan een project hangen
- ZOE-36 - Het paneel Mijn todo's op Home

## Stand in v1

Alles staat aan; een todo aan een project hangen staat achter de flag `werk` (beginwaarde uit) en het recht `werk.gebruiken`.

## Wat anders moet dan in v1

- De afbakening besloot: Zoeken en inbox gaat mee zoals het is.
- knelpunt 1: De tekst van een privétodo komt in `command_receipt`
- knelpunt 2: Afgevinkte todo's blijven in de tabel
- knelpunt 3: Een todo naar een project controleert alleen het recht `werk.gebruiken`
- knelpunt 4: Geen spoor van toevoegen, wijzigen en weghalen
- knelpunt 5: `eigen_todo.gebruiker_id` verwijst naar `gebruiker` zonder regel voor verwijderen

## Hangt af van

Projecten voor het hangen aan een project (Milestone 2); Home (deze milestone).

## Open vragen

Geen.
