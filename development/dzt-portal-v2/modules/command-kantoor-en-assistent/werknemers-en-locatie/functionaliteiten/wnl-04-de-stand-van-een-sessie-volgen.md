# WNL-04 De stand van een sessie volgen

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit de opeenvolging van seinen houdt de server per sessie een stand bij (aan het werk, wacht op jou, klaar, gesloten), met de taaklijst, de afsluiting en het aantal keren dat de sessie is samengevat.
- **Stand in v1:** aan, met het sein (zie [WNL-03](wnl-03-het-portaal-ontvangt-een-sein.md)).
- **Wie:** geen persoon; een regel, geen AI (`werknemers/kern.mjs:3`).
- **Schermen:** geen eigen scherm; de stand staat op het bord ([WNL-09](wnl-09-het-scherm-werknemers-op-het-portaal.md)).
- **Routes, functie of taak:** functies `na` (`werknemers/kern.mjs:80-96`) en `pasPlanToe` (`werknemers/kern.mjs:66-77`), aangeroepen vanuit `zet` (`werknemers/routes.mjs:39`).
- **Regels:**
  - De standen zijn `bezig`, `wacht`, `klaar` en `gestopt` (`migraties/1293-werknemers.sql:20`). Een nieuwe sessie begint als `klaar` (`werknemers/kern.mjs:81`).
  - Velden die een sein niet noemt (titel, computer, map, branch, link) blijven staan (`werknemers/kern.mjs:83`). Elk sein zet `laatst` op nu (`werknemers/kern.mjs:82`).
  - `start`: alleen een nieuwe of gesloten sessie wordt `klaar`; anders blijft de stand, ook bij hervatten na een samenvatting (`werknemers/kern.mjs:86`).
  - `vraag` en `verder`: `bezig` (`werknemers/kern.mjs:87`).
  - `wacht`: `wacht`, met `wacht_sinds` alleen bij de eerste keer; een tweede `wacht` houdt de eerste tijd (`werknemers/kern.mjs:88`; toets `werknemers/toets.mjs:32`).
  - `plan`: de taaklijst bijwerken en `bezig` (`werknemers/kern.mjs:89`).
  - `afsluiting`: de afsluiting opslaan en `bezig` (`werknemers/kern.mjs:90`).
  - `compact`: de teller `compacties` plus één; de stand blijft (`werknemers/kern.mjs:91`).
  - `klaar`: `klaar`; `einde`: `gestopt` (`werknemers/kern.mjs:92-93`).
  - Elke stand behalve `wacht` maakt `wacht_sinds` en `gemeld` leeg (`werknemers/kern.mjs:84`).
  - De taaklijst: `items` vervangt de hele lijst; `advance` rondt de lopende stap af en start de eerste open stap erna; `done` rondt de genoemde stappen af (nummers vanaf 1); `start` zet de genoemde stap op lopend en een andere lopende stap terug op open (`werknemers/kern.mjs:66-77`).
- **Gegevens:** de rij in `ai_sessie` (velden `stand`, `taken`, `afsluiting`, `compacties`, `laatst`, `wacht_sinds`, `gemeld`).
- **Toets:** `werknemers/toets.mjs:15-44`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `na` | `werknemers/kern.mjs:80` |
| `pasPlanToe` | `werknemers/kern.mjs:66` |
| `SOORTEN` | `werknemers/kern.mjs:9` |
