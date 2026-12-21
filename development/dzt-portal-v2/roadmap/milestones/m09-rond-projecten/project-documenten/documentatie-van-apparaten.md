# Feature: De documentatie van de apparaten van een project bijhouden

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-documenten](../../../../v1/modules/werk/project-documenten/project-documenten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team leest en houdt per project de apparaten, documenten en toegangsregels bij: toevoegen, wijzigen, weghalen, een wachtwoord tonen en een apparaat vervangen. Bovenaan staat hoe het team op afstand inlogt, met een lijst van de verbindingen. Per login kiest het team of de klant hem in Mijn DZT ziet. Meldingen uit de monitoring zonder documentatie zijn aan een regel te koppelen, apparaten zijn in eigen groepen te zetten en een project staat op een klik offline op het toestel.

## Vervangt uit v1

- PDO-10 - De documentatie van een project lezen
- PDO-11 - Een regel toevoegen
- PDO-12 - Een regel wijzigen
- PDO-13 - Een regel weghalen
- PDO-14 - Een wachtwoord tonen
- PDO-15 - Klant mag zien
- PDO-16 - Een apparaat vervangen
- PDO-22 - Meldingen zonder documentatie koppelen
- PDO-23 - Eigen groepen van apparaten
- PDO-24 - Inloggen op afstand
- PDO-25 - Verbindingen vastleggen
- PDO-48 - De documentatie offline op het toestel

## Stand in v1

Aan. Er zijn twee schermen: met de vlag `projectdoc.punten` (begint uit) het scherm met tegels, waar ook de eigen groepen staan. Offline op het toestel staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Project-documenten gaat mee zoals het is, in het algemene portaal.
- knelpunt 8: Weghalen van een regel laat geen geschiedenis achter
- knelpunt 9: Een tikfout herstellen telt als vervanging
- knelpunt 14: Namen en vaste gegevens in de code
- knelpunt 16: De duur van een verbinding is wat iemand aanklikt
- knelpunt 17: Twee schermen voor de documentatie
- knelpunt 18: De partner kan wachtwoorden tonen en regels wijzigen
- knelpunt 20: De sortering op stand mist `geinstalleerd`

## Hangt af van

De projectpagina (Projecten, milestone 2), Storingen in Service (milestone 4) voor de meldingen, Mijn DZT (milestone 10) voor wat de klant ziet en het offline werken van het scherm van Werk (Werk-scherm, milestone 4).

## Open vragen

Mag een partner van het project wachtwoorden tonen en regels wijzigen (knelpunt 18; open vraag in de ontleding van v1).
