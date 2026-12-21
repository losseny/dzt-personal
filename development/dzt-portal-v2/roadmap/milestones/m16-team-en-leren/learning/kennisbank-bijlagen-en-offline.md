# Feature: De kennisbank: scripts en bestanden, export en offline

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [Learning](../../../../v1/modules/team-en-leren/learning/learning.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Team en leren](../../../afbakening/team-en-leren.md)

## Wat de gebruiker kan

Het team leest en downloadt scripts en bestanden bij een artikel, voegt er een toe of zet een nieuwe versie; de eigenaar laat een bijlage vervallen. De hele kennisbank is te exporteren voor offline gebruik en artikelen staan offline op het toestel. De laatste import uit Notion bracht de artikelen over.

## Vervangt uit v1

- LRN-45 - Scripts en bestanden lezen en downloaden
- LRN-46 - Een script of bestand toevoegen of een nieuwe versie zetten
- LRN-47 - Een bijlage laten vervallen
- LRN-48 - De hele kennisbank exporteren voor offline
- LRN-49 - Artikelen offline op het toestel
- LRN-50 - De laatste import uit Notion

## Stand in v1

Bijlagen staan achter de flag `learning.kennis.bijlagen` (false) en de export achter `learning.kennis.export` (false). Offline alleen met de offline-stand van het portaal; de import uit Notion is een eenmalige opdracht op de server.

## Wat anders moet dan in v1

- De afbakening besloot: Learning gaat mee zoals het is; de kennisbank wordt ook door het team en door Claude gebruikt.
- knelpunt 8: Daglimieten tellen in de audit
- knelpunt 10: Vervallen controleert anders op de eigenaar

## Hangt af van

De kennisbank lezen, zoeken, vragen en bijwerken (deze milestone); de offline-stand van het portaal; de team-MCP voor de bijlagen.

## Open vragen

Geen.
