# PRV-37 Financiën: de kwartaalstand voor de board

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de board-tips (module Kantoor-motor) krijgen alleen de stand van het kwartaaldoel: het kwartaal, het doel, de winst, of die
  winst een raming is en het tekort. Geen omzet, kosten, klanten of facturen.
- **Stand in v1:** achter de flag `cc.financien` (true); uit = de board krijgt niets (`financien/routes.mjs:87`). De board-tips hebben
  hun eigen schakelaar (module Kantoor-motor).
- **Wie:** de server, voor de board-tips.
- **Schermen:** geen eigen scherm; de stand komt in de board-tips (`kantoor/tips.mjs:91-92`).
- **Routes, functie of taak:** `kwartaalVoorBoard` (`financien/routes.mjs:86-90`), `boardStand` (`financien/kern.mjs:413-416`);
  aangesloten in `server.mjs:1002` en `server.mjs:1679`.
- **Regels:** bedragen in hele euro's als tekst (`financien/kern.mjs:412-415`).
- **Gegevens:** leest wat PRV-30 leest.
- **Toets:** `financien/toets.mjs:180`, `financien/toets.mjs:317`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kwartaalVoorBoard` | `financien/routes.mjs:86` |
| `boardStand` | `financien/kern.mjs:413` |
