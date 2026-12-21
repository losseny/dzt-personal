# KTM-33 Ketenacties: afvinken en nieuwe stap

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na Ja vinkt het Kantoor de volgende stap van een keten af in Notion (en maakt hem eerst huidig als dat nog niet zo is), of zet een nieuwe stap in een keten.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** voorgesteld door de projectleider of Chief (afvinken) en de projectleider (stap) (`kantoor/kern.mjs:450-451`), of door de code bij een rij van Open; Ja van de eigenaar.
- **Schermen:** het voorstel in het gesprek.
- **Routes, functie of taak:** keuring `afvinken` en `nieuwestap` (`kantoor/kern.mjs:520-533`); `doeZelf` takken `nieuwestap` en `afvinken` (`kantoor/motor.mjs:592-613`); het schrijven zelf in `ketens/schrijf.mjs` (`maakStap`, `vinkAf`; module Regels en ketens).
- **Regels:** alleen op een keten uit de context en dat zijn alleen ketens die rood of oranje staan (`kantoor/kern.mjs:298`, `kantoor/kern.mjs:521-522`). Stapnaam 3 tot 120 tekens met de getallentoets; soort `do`, `draft` of `wait` (`kantoor/kern.mjs:529-532`). Afvinken en een nieuwe stap in dezelfde keten niet in één reeks (`kantoor/kern.mjs:677`). Nog niet huidig: in één schrijfactie van Open naar Klaar (`kantoor/motor.mjs:604-606`).
- **Gegevens:** via Notion de ketens; geen eigen tabel.
- **Toets:** `kantoor/toets.mjs:136`, `kantoor/toets.mjs:144`, `kantoor/toets.mjs:163`.
- **Zekerheid:** `[gecontroleerd]` voor het Kantoor-deel; wat `vinkAf` en `maakStap` in Notion doen is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `afvinken` en `nieuwestap` in `keurEen` en `doeZelf` | `kantoor/kern.mjs:520`, `kantoor/kern.mjs:526`, `kantoor/motor.mjs:592`, `kantoor/motor.mjs:602` |
