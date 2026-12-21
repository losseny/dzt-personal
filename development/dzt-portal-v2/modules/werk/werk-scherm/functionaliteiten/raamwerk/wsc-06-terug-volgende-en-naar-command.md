# WSC-06 Terug, Volgende en Naar Command

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie manieren om verder te gaan: Terug op een ticket gaat naar het lijstscherm waar je vandaan kwam; Volgende in de kop opent de volgende open zaak; Naar Command onderin het menu gaat naar Command.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** Volgende en Terug iedereen; Naar Command zie Regels.
- **Schermen:** de kop (`.appbar`, `werk/scherm.js:4964-4965`); onderin de lade en de zijbalk (`.voetnav`, `werk/scherm.js:57-61`).
- **Routes, functie of taak:** geen route; `vorigScherm` (`werk/scherm.js:269`, `werk/scherm.js:5065`), `volgendeBalk` (`werk/scherm.js:4964`, `werk/scherm.js:5009`), `naarCommand` (`werk/scherm.js:57-61`).
- **Regels:**
  - `vorigScherm` onthoudt bij elke wijziging van de hash de vorige hash, behalve als die een ticket was (`werk/scherm.js:5065`). Het gebruik van `vorigScherm` op het ticket hoort bij de module Service.
  - Volgende in de kop staat alleen op Mijn werk en het ticket en alleen als er een volgende is (`werk/scherm.js:5009`). Welke de volgende is (`volgendeDoel`, `werk/scherm.js:399-403`) hoort bij de module Service.
  - Naar Command: op een eigen adres (`learning.`, `uren.`, `service.`, `projecten.`, `sales.`, `portal.`) alleen als `/api/ik` `command` zegt; op andere adressen altijd. De link is `/command` op het portaal, `https://app.dztechnologies.dev/` vanaf een eigen adres en `/` op `app.` (`werk/scherm.js:58-60`). De link komt er maar één keer (`werk/scherm.js:59`).
  - In het portaalmenu telt `/werk` als de module Projecten, Dev, Chat of Mijn werk, afhankelijk van de hash (`dzt-schil.js:699`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naarCommand` | `werk/scherm.js:57` |
| `volgendeBalk` | `werk/scherm.js:4964` |
| `vorigScherm` | `werk/scherm.js:269`, `werk/scherm.js:5065` |
