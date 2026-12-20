# RIT-17 Het doorbelastingstarief per km

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het tarief per km dat de klant betaalt, los van wat de medewerker krijgt, met een ingangsdatum. Het wordt gebruikt voor het factuurvoorstel (RIT-18) en voor de reiskosten van een project (RIT-29).
- **Stand in v1:** aan; geen flag (`ritten.mjs:369-381`).
- **Wie:** lezen met `rit.overzicht` of `factuur.lezen` (`ritten.mjs:370`); toevoegen met `tarief.schrijven`, dat alleen de eigenaar houdt (`ritten.mjs:375`, `server.mjs:321-322`).
- **Schermen:** Command, Instellingen › Tarieven, de kaart Doorbelasten aan de klant (`app.js:1999-2013`, `app.js:3175`).
- **Routes, functie of taak:** `GET /api/ritdoorbelasting` (`ritten.mjs:369`), `POST /api/ritdoorbelasting` (`ritten.mjs:374`); het tarief van een dag: `DOORBELAST_OP` (`ritten.mjs:54`).
- **Regels:**
  - 0 tot en met 500 hele centen per km en een ingangsdatum (`ritten.mjs:376-377`).
  - Eén tarief voor alle vervoer; het geldende is het laatst ingegane op of voor de datum (`ritten.mjs:54`).
  - Alleen toevoegen; de database weigert wijzigen en verwijderen (`migraties/017-ritten-export-factuur-amex.sql:29`).
  - Audit `rit.doorbelasting` (`ritten.mjs:379`).
- **Gegevens:** schrijft en leest `rit_doorbelasting`.
- **Toets:** `toets.mjs:2114-2118`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/ritdoorbelasting'`, `DOORBELAST_OP`, `doorbelastKaart` | `ritten.mjs:374`, `ritten.mjs:54`, `app.js:1999` |
