# Feature: Uren schrijven zonder verbinding

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker schrijft uren als er geen verbinding is; ze wachten op het toestel en gaan mee zodra de verbinding terug is. Iedereen met eigen uren.

## Vervangt uit v1

- URN-41 - Offline in de Uren-app: kopie en wachtrij (achter een vlag)
- URN-42 - Offline in Command: uren in de wachtrij

## Stand in v1

In de Uren-app staat offline achter de flag `uren.offline` (uit). De wachtrij van Command staat aan, maar het scherm is doorgestuurd.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 13: Twee offline-mechanismen met verschillende regels

## Hangt af van

Uren vastleggen en Eén scherm voor uren (deze milestone).

## Open vragen

Geen.
