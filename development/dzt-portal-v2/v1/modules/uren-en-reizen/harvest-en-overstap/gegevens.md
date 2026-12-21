# Harvest en overstap: gegevens

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `harvest_factuur` | Het archief van Harvest-facturen: nummer, klant, status zoals Harvest (`draft`, `open`, `paid`, `closed`), datums, bedragen in centen, regels, het ruwe API-antwoord (`ruw`) en de betaalstand van het portaal (`portaal_betaald_op`, `portaal_betaald_door`, `portaal_betaald_gezet`) | `migraties/1317-harvest-facturen.sql:7`; `migraties/1318-harvest-factuur-ruw.sql:3`; `migraties/1375-harvest-betaald-portaal.sql:4`, `migraties/1375-harvest-betaald-portaal.sql:10` | geschreven door `harvest.mjs:180`; gelezen door `harvest.mjs:215`, `overstap.mjs:62`; ook door `facturen.mjs`, `inkoop/exact.mjs`, `po/po.mjs` (andere modules) |
| `gebruiker` | Accounts; de import vult `email`, `naam`, `rol` (alleen de eerste keer), `actief`, `uren_week`, `harvest_id`, `harvest` | `migraties/001-basis.sql:5` | geschreven door `harvest.mjs:72`, `migraties/008-rollen-uit-harvest.sql:4`; gelezen door `harvest.mjs:132`, `harvest.mjs:137`, `overstap.mjs:48` |
| `klant` | Klanten; de import vult `naam`, `adres`, `valuta`, `actief`, `harvest_id`, `harvest` bij een nieuwe klant en daarna alleen `harvest` | `migraties/001-basis.sql:16`; `samengevoegd_in` in `migraties/1282-integrator-per-project.sql:9` | geschreven door `harvest.mjs:80`; gelezen door `harvest.mjs:96`, `harvest.mjs:181`, `overstap.mjs:24`, `overstap.mjs:34`, `overstap.mjs:42` |
| `taak` | Taken; de import overschrijft naam, factureerbaar en actief | `migraties/001-basis.sql:26` | geschreven door `harvest.mjs:88`; gelezen door `harvest.mjs:105`, `harvest.mjs:137` |
| `project` | Projecten; de import vult een nieuw project en daarna alleen `harvest` | `migraties/001-basis.sql:35`; `facturatiemodel` in `011-facturen.sql` | geschreven door `harvest.mjs:95`; gelezen door `harvest.mjs:105`, `harvest.mjs:116`, `harvest.mjs:137`, `overstap.mjs:24-45` |
| `project_taak` | Taak per project, met factureerbaar, actief en de Harvest-kopie (met het uurtarief) | `migraties/001-basis.sql:47` | geschreven door `harvest.mjs:104`; gelezen door `harvest.mjs:119` |
| `tarief` | Verkooptarieven in centen per uur met ingangsdatum | `migraties/009-uren-week.sql:50` | geschreven door `harvest.mjs:114`; gelezen door `harvest.mjs:122`, `overstap.mjs:37` |
| `uur` | Urenregels; de import vult ook `vergrendeld`, `factuur`, `harvest_id`, `harvest` | `migraties/001-basis.sql:57` | geschreven door `harvest.mjs:135`; gelezen door `harvest.mjs:131`, `harvest.mjs:148`, `overstap.mjs:25`, `overstap.mjs:35`, `overstap.mjs:52-53` |
| `uur_week` | Weekstatus per medewerker | `migraties/009-uren-week.sql:7` | gelezen door `harvest.mjs:130` |
| `audit_event` | Regel `harvest.import` per import en `migratie.rollen` uit 008 | `migraties/004-audit-en-idempotentie.sql:3` | geschreven door `harvest.mjs:151`, `migraties/008-rollen-uit-harvest.sql:11` |
| `factuur` | Facturen van het portaal; gelezen om dubbele nummers uit het archief weg te laten | `migraties/011-facturen.sql:22` | gelezen door `harvest.mjs:216` |
| `factuur_teller` | De doorlopende teller (`jaar` 0) | `migraties/011-facturen.sql:72` | gelezen door `overstap.mjs:61` |
| `instelling` | Sleutels `bedrijf` en `bon_opslag` | `migraties/011-facturen.sql:16` | gelezen door `overstap.mjs:19`, `overstap.mjs:57` |
| `care_contract` | Care-contracten per project | `migraties/023-care-contracten.sql:5` | gelezen door `overstap.mjs:43` |
| `rit_doorbelasting` | Km-tarief voor klanten | `migraties/017-ritten-export-factuur-amex.sql:22` | gelezen door `overstap.mjs:57` |

De kolommen `access_subject` en `google_subject` op `gebruiker` (gelezen door `overstap.mjs:48`) komen uit `003-identiteit-en-rechten.sql` en `401-google-login.sql`. De kolommen `factuur_adres`, `btw_behandeling` en `btw_nummer` op `klant` (gelezen door `overstap.mjs:24`) staan in `011-facturen.sql`.

Eenheden en vaste afspraken:

- Uren in hele minuten: `hours` maal 60, afgerond, 1 tot en met 1440 (`harvest.mjs:126-127`). De decimale uren blijven in `uur.harvest` (`harvest.mjs:124`).
- Contracturen: `weekly_capacity` in seconden gedeeld door 3600 (`harvest.mjs:76`).
- Geld in hele centen: tarieven afgerond van euro naar centen (`harvest.mjs:115`); factuurbedragen via `parseEur` als tekst (`harvest.mjs:162`).
- Elke tabel van de stamdata en `uur` heeft `harvest_id` (uniek) en `harvest` (het ruwe record) (`migraties/001-basis.sql:2-3`, `migraties/001-basis.sql:12-13`).
- Een week begint op maandag (`date_trunc('week', ...)`, `harvest.mjs:131-132`).
