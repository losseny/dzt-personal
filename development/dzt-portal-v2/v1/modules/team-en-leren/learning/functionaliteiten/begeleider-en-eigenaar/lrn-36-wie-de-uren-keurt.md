# LRN-36 Wie de uren van een stagiair keurt

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per stagiair staat wie zijn urenweek goedkeurt: de begeleider (standaard) of de eigenaar. De eigenaar zet het om met één klik in het overzicht of met de opdrachtregel. Of iemand als stagiair telt (`stage`), zet de opdrachtregel.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** alleen de eigenaar, niet de agent (`learning/routes.mjs:553`; RLS `zetten` op `learning.profiel`, `migraties/961-learning.sql:144`).
- **Schermen:** `#overzicht`, de regel "Uren keurt" (`learning.js:845-851`).
- **Routes, functie of taak:** `POST /api/learning` met `keurder` (`learning/routes.mjs:552-560`); `npm run learning -- keurder` en `-- stage` (`scripts/learning.mjs:55-76`); `learning.urenkeurder` en `learning.op_stage` voor Uren (`migraties/991-stagiair-uren.sql:16-17`, `migraties/1312-stage-route-basis.sql:4-5`).
- **Regels:** `keurder` is `begeleider` of `eigenaar` (`migraties/991-stagiair-uren.sql:12`). De keuze komt in de audit als `learning.keurder` met alleen ids en de keuze; dit is de enige audit van het leerdeel (`learning/routes.mjs:9-11`, `learning/routes.mjs:557-558`). Uren leest de keurder buiten de Learning-context via de functie met `SECURITY DEFINER` (`uren.mjs:772-777`; module Uren). `learning.op_stage` geldt voor de routes `it`, `dev` en `basis` met `stage = true` (`migraties/1312-stage-route-basis.sql:4-5`).
- **Gegevens:** schrijft `learning.profiel.keurder`, `learning.profiel.stage`, `audit_event`.
- **Toets:** `learning/toets.mjs:248`, `learning/toets.mjs:281`, `learning/toets.mjs:289`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'keurder'` | `learning/routes.mjs:552` |
| `keurderRij` | `learning.js:845` |
| `learning.urenkeurder`, `learning.op_stage` | `migraties/991-stagiair-uren.sql:16`, `migraties/1312-stage-route-basis.sql:4` |
