# SRV-46 Een database uit fase 1 overnemen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `neemOver` zet het eigendom van de database en alles erin over van de app-rol naar de eigenaar-rol.
- **Stand in v1:** aan als functie; aangeroepen door `setup.mjs`, `toets.mjs` en `werk/projecttaken.mjs` (zoeken op de naam).
- **Wie:** een superuser, verbonden met de database (`db.mjs:53`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `neemOver(su)` (`db.mjs:56-61`).
- **Regels:** de database krijgt `dzt_uren_eigenaar` als eigenaar; alles van `dzt_uren` gaat naar `dzt_uren_eigenaar`; het schema `public` ook en `CREATE` op `public` wordt ingetrokken voor iedereen (`db.mjs:58-60`). Het commentaar zegt dat opnieuw draaien mag (`db.mjs:54`).
- **Gegevens:** geen tabellen; eigendom in de database.
- **Toets:** `toets.mjs:37-58`.
- **Zekerheid:** `[gecontroleerd]`. Waarom `werk/projecttaken.mjs` deze functie importeert is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `neemOver` | `db.mjs:56` |
