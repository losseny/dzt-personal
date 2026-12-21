# Feature: De knoppen in de kopbalk

> **Status:** gepland
> **Milestone:** [Milestone 1: Het fundament](../m01-fundament.md)
> **Module in v1:** [Schil](../../../../v1/modules/schil-en-home/schil/schil.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een gebruiker maakt vanuit de kopbalk snel een ticket, met `@naam`, `#klant` en een deadline in de titel. Hij opent zijn taken, gaat met Volgende langs wat op hem wacht, opent de chat, ververst de geïnstalleerde app en deelt het scherm met een link die het inloggen overleeft.

## Vervangt uit v1

- SCH-27 - Snel een ticket maken
- SCH-28 - Snelle invoer in de tickettitel: `@naam`, `#klant` en een deadline
- SCH-29 - De knop Mijn taken in de kopbalk
- SCH-30 - De knop Volgende: langs wat op je wacht
- SCH-31 - De chatknop in de kopbalk
- SCH-32 - De verversknop in de geïnstalleerde app
- SCH-33 - Het scherm delen met een link die het inloggen overleeft

## Stand in v1

Alles staat aan. Mijn taken en Volgende alleen op het portaal; de chatknop voor wie `teambord` heeft in `/api/ik`; de verversknop alleen in een geïnstalleerde app zonder muis; de deelknop alleen op het portaal.

## Wat anders moet dan in v1

- De afbakening besloot: de schil gaat mee, maar anders. In v2 krijgt elk van de drie portalen een eigen schil op gedeelde bouwstenen.
- knelpunt 2: Het portaalblok is één functie van 641 regels (telling)
- knelpunt 8: Namen die niet meer kloppen met wat ze doen
- knelpunt 9: Veel luisteraars en klokken per open tabblad
- knelpunt 10: Dezelfde gegevens meer keren opgehaald

## Hangt af van

Service voor tickets (Milestone 4); Volgende van Home (Milestone 6); de chat (Milestone 14).

## Open vragen

Geen.
