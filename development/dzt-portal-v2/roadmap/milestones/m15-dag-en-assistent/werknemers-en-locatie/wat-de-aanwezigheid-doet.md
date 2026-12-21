# Feature: Wat de aanwezigheid doet: rust, chip, avond en herinnering

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Werknemers en locatie](../../../../v1/modules/command-kantoor-en-assistent/werknemers-en-locatie/werknemers-en-locatie.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Buiten werktijd dempt de rust werkpushes. Op Vandaag staan een chip met de stand en de avondstand. Bij aankomst op kantoor komt een herinnering aan de todo's voor op kantoor.

## Vervangt uit v1

- WNL-16 - Rust en het dempen van werkpushes
- WNL-17 - De chip op Vandaag
- WNL-18 - De avondstand op Vandaag
- WNL-19 - De herinnering bij aankomst op kantoor

## Stand in v1

Alles alleen bij `aanwezig` aan (begint uit); de chip in de schaduw met "(proef)". De herinnering hangt ook aan `kantoor.herinnering` (aan) en `todo.postgres` (uit).

## Wat anders moet dan in v1

- De afbakening besloot: Werknemers en locatie gaat mee zoals het is (herzien op 21 december 2026); portaal ontwikkeling.
- knelpunt 3: De remmen staan in het geheugen
- knelpunt 11: De herinnering probeert het één keer
- knelpunt 12: De herinnering werkt ook in de schaduw
- knelpunt 13: Drie schakelaars voor de herinnering
- knelpunt 16: De rust is een regel van werktijd uit een ander domein

## Hangt af van

Aanwezigheid bepalen (deze milestone), de push van achtergrond-en-ai en de todo's (vandaag-en-dag).

## Open vragen

Wie in het team krijgt dit in v2, nu het in v1 voor één persoon is gebouwd? Nog niet besloten.
