# SRV-10 De actieve gebruiker en zijn rechten

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een gekeurde identiteit zoekt de server het account en bouwt het object `ik` dat elke route krijgt: id, e-mail, naam, rol, hoe hij binnenkwam en de set permissies.
- **Stand in v1:** aan.
- **Wie:** elk aangemeld verzoek.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `gebruiker(id)` (`server.mjs:488-525`); `rechtenNa` (`hulp.mjs:59`).
- **Regels:**
  - Met een Access-identiteit zoekt hij op `access_issuer` en `access_subject`. Bestaat die koppeling nog niet, dan koppelt hij op e-mail, alleen als dat account nog geen `access_subject` heeft en geen agent is, met de audit-actie `gebruiker.access_gekoppeld` (`server.mjs:497-508`).
  - Daarna leest hij nog één keer op issuer en subject, voor twee gelijktijdige eerste verzoeken (`server.mjs:509-511`).
  - Met een eigen sessie zoekt hij op het id van de gebruiker; lokaal op e-mail (`server.mjs:513-517`).
  - Een inactief account of een account met de rol `agent` geeft `null` (`server.mjs:518`).
  - De koppeling krijgt het id en e-mailadres van de eigenaar, de rol `agent`, een eigen `agentId` en de vaste rechten uit `AGENT_RECHTEN`; alleen als het agent-account actief is en de eigenaar bestaat (`server.mjs:377`, `server.mjs:490-496`).
  - De permissies zijn die van de rol uit `rol_permissie` min de modules die voor deze persoon uit staan in `gebruiker_uit` (`server.mjs:519-521`, `hulp.mjs:44-59`).
  - Rechten die beginnen met `geld.`, `bank.`, `factuur.` of `tarief.` blijven alleen bij het account van de eigenaar (`server.mjs:322`, `server.mjs:524`).
  - `ik.access` is waar als de identiteit uit een Access-JWT komt (issuer en subject, niet lokaal, geen eigen sessie) (`server.mjs:523-524`).
- **Gegevens:** leest `gebruiker`, `rol_permissie`, `gebruiker_uit`; schrijft `gebruiker` (koppeling) en `audit_event`.
- **Toets:** `toets.mjs:226-235` (koppelen op e-mail, ander subject geweigerd), `toets.mjs:336` (rechtenmatrix), `toets.mjs:2185` (een module uit).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gebruiker` | `server.mjs:488` |
| `GELD_RECHT` | `server.mjs:322` |
| `AGENT`, `AGENT_RECHTEN` | `server.mjs:375-377` |
| `MODULES`, `rechtenNa`, `modulesVan` | `hulp.mjs:44`, `hulp.mjs:59`, `hulp.mjs:61` |
