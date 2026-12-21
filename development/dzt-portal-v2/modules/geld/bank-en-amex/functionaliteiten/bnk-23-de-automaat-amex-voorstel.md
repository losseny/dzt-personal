# BNK-23 De automaat AMEX-voorstel

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke zes uur deelt de server open AMEX-regels in met de vaste regels (BNK-20) en vraagt daarna een voorstel van het model voor wat open is en nog geen voorstel had (BNK-21).
- **Stand in v1:** aan; geen schakelaar in de code van de taak (`server.mjs:2020-2027`).
- **Wie:** de server, voor de eigenaar (`EIGENAAR`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `elke('amex-voorstel', 6 * 60 * 60e3, …)` (`server.mjs:2020`). Soort `ai` in `SOORT` (`achtergrond.mjs:47`).
- **Regels:** eerst `deelIn` met `agendaProjecten` en de agendalezer `leesAgendaKort`; een fout bij de agenda laat de ronde doorgaan zonder agenda (`server.mjs:2021-2023`). Dan `voorstelRonde` zonder maand (`server.mjs:2024`). Het log bevat alleen tellingen (`server.mjs:2025`). Een mislukt voorstel geeft de status `fout` met een korte code (`server.mjs:2026`).
- **Gegevens:** zie BNK-20 en BNK-21.
- **Toets:** de functies in `amex/toets.mjs:223-292`; de taak zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| taak `amex-voorstel` | `server.mjs:2020` |
