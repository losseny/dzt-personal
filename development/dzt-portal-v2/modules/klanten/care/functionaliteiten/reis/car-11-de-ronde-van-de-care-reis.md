# CAR-11 De ronde van de Care-reis

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur vanaf 07:00 loopt een ronde de lopende contracten na en zet elk moment van vandaag en de afgelopen 14 dagen één keer klaar: een mailvoorstel in Command (CAR-12), een ticket in Service (CAR-13) of een rij op Open (CAR-14). In de schaduw legt hij alleen vast wat hij zou doen.
- **Stand in v1:** schaduw: `care.reis` begint uit, `care.reis.schaduw` begint aan (`migraties/1134-care-reis.sql:39-42`); met die beginwaarden is de stand `schaduw` (`care/ronde.mjs:31`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** geen gebruiker; de taak draait met het account van de eigenaar als die actief is (`server.mjs:2178-2179`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de taak `care-reis`, `3600e3` (`server.mjs:2176-2183`); functie `careReisRonde` (`care/ronde.mjs:30-64`).
- **Regels:** vóór 07:00 Nederlandse tijd niets (`server.mjs:2177`, `server.mjs:1817`). Stand `aan` met `care.reis`, `schaduw` met alleen `care.reis.schaduw`, anders `uit` (`care/ronde.mjs:31-32`). Contracten: geen democlant, al gestart en niet langer dan 14 dagen geleden geëindigd (`care/ronde.mjs:23-27`). Een moment dat al een rij heeft, wordt overgeslagen, behalve een rij `schaduw` of `fout` als de stand `aan` is (`care/ronde.mjs:41-43`). In de schaduw komt alleen een rij met stand `schaduw` (`care/ronde.mjs:44-47`). Aan: `zetKlaar`, daarna een rij `open` met een eventuele code, ticket of concept; een bestaande rij wordt alleen overschreven als hij `schaduw` of `fout` was (`care/ronde.mjs:50-53`). Audit `care.moment` zonder gebruiker (`care/ronde.mjs:54`). Een fout geeft een rij `fout` met code `db` (`care/ronde.mjs:56-59`). In log en opslag alleen ids, sleutels en codes (`care/ronde.mjs:10`, `server.mjs:2181`). De gebruiker kan een moment niet wissen: `REVOKE DELETE` (`migraties/1134-care-reis.sql:44-46`).
- **Gegevens:** schrijft `care_moment`, `audit_event`; leest `care_contract`, `klant`, `gebruiker`, `feature_flag`.
- **Toets:** `care/toets.mjs:99` (schaduw), `care/toets.mjs:106`, `care/toets.mjs:113`, `care/toets.mjs:186`, `care/toets.mjs:199`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De taak `care-reis`, `careReisRonde`, `leesContracten` | `server.mjs:2176`, `care/ronde.mjs:30`, `care/ronde.mjs:23` |
