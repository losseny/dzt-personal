# Datamodel: toetsen

**Module:** [Datamodel](datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | FUND-01: migreren over een database uit de eerste fase, de overname, alle migraties in één ronde, de omzetting naar minuten en centen, opnieuw draaien geeft niets, een gewijzigde hash stopt (`toets.mjs:37-70`). FUND-08: de app-rol kan audit, rechten en vlaggen niet wijzigen, de rechten van de techlead uit migratie 1560, `app.import` werkt niet voor de app-rol, de trigger op `audit_event` geldt ook voor de eigenaar-rol (`toets.mjs:72-92`) |
| `bouwpoort.mjs` | ja, eerste stap van `toets:bouw` (`package.json:17`) | De zelftoets van `keurMigraties` (`bouwpoort.mjs:49-54`) en de keuring van de echte map (`bouwpoort.mjs:60-65`) |
| `klanten/toets-crm.mjs` | ja (`package.json:18`) | 1216 heen, terug en weer heen, alleen als 1216 de laatste is (`klanten/toets-crm.mjs:132-136`) |
| `ketens/toets-db.mjs` | ja (`package.json:18`) | 1217 heen, terug en weer heen, alleen als 1217 de laatste is (`ketens/toets-db.mjs:89-93`) |
| `mail/toets-todo-db.mjs` | ja (`package.json:18`) | 1210 heen, terug en weer heen, alleen als 1210 de laatste is (`mail/toets-todo-db.mjs:100-103`) |
| toetsen van modules | per module | Roepen `migreer` aan en kijken of hun migratie in de uitkomst zit; voorbeelden: `werk/toets-storing.mjs:55`, `salesdb/toets-kansen.mjs:20`, `care/toets-rapport.mjs:94`. Zoeken op `migreer(`, `terugMigratie` en `schema_migratie` in bestanden met `toets` in de naam geeft 178 regels |
| `herstelproef.mjs` | via `toets.mjs:30` en `toets.mjs:1552` (FUND-09) | Na een herstel moet het hoogste nummer in `schema_migratie` gelijk zijn aan de laatste migratie op schijf (`herstelproef.mjs:59-61`) |

Elke toetsdatabase is een kopie van een sjabloon waarin alle migraties al zijn toegepast, tenzij het sjabloon niet lukt of is uitgezet (`toetsdb.mjs:64-90`, `toetsdb.mjs:94`, `toetsdb.mjs:113-115`).

## Wat de toetsen niet dekken, voor zover te zien

- De drie toetsen op terugdraaien lopen alleen als hun migratie de laatste is; op het meetpunt is 1650 de laatste, dus het blok wordt overgeslagen (`klanten/toets-crm.mjs:133`, `ketens/toets-db.mjs:90`, `mail/toets-todo-db.mjs:100`).
- Voor de andere 59 terugscripts is geen toets gezocht of gevonden `[onbekend]`.
- De opdracht `terugmigratie` in `uitrol.mjs`: in `uitrol-toets.mjs` is op dat woord niets gevonden.
- De optie `tot` van `migreer`: geen aanroep gevonden.
- De sortering op getal en het overslaan van een bestand met een andere naam in `db.mjs` (de bouwpoort toetst de naam wel).
- Twee processen die tegelijk migreren (het advisory lock).
- De toetsen van de regels per groep (sloten, beveiliging per rij, unieke indexen) staan in de toetsen van de modules; die zijn hier niet gelezen.

De toetsbestanden zijn niet regel voor regel gelezen, behalve `toets.mjs:30-100`.
