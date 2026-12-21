# URN-09 Een week goedkeuren

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beoordelaar keurt een ingediende week goed, met een optionele opmerking die de medewerker bij die week ziet. De regels worden vergrendeld en krijgen het tarief van die dag.
- **Stand in v1:** aan; geen flag in de code van de route (`uren.mjs:825-836`). De knop in Command hoort bij het scherm `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.goedkeuren`; niet de eigen week, behalve de eigenaar; bij een stagiair alleen de eigenaar of de begeleider.
- **Schermen:** Command (`app.js:744-747`); Uren-app Rapport, blok Wacht op goedkeuring (`urenapp/urenapp.js:1195-1211`, `urenapp/urenapp.js:1244`).
- **Routes, functie of taak:** `POST /api/goedkeuren` (`uren.mjs:825-836`).
- **Regels:** de opmerking is tekst van hooguit 500 tekens (`uren.mjs:830`). De week moet `ingediend` zijn (`uren.mjs:832`). De regels van nu moeten gelijk zijn aan de ingediende regels, anders 409 (`uren.mjs:833`). `keurGoed` (`uren.mjs:782-786`) zet `vergrendeld`, schrijft `kosttarief_cent` en `verkooptarief_cent` volgens `TARIEF_SQL` (`uren.mjs:123-128`: kost per medewerker, verkoop per project en taak of anders per project, de laatste ingangsdatum op of voor de dag van de regel) en verhoogt `row_version`; de opmerking komt in `uur_week.reden`. Audit `week.goedgekeurd`, met `eigen` bij de eigen week (`uren.mjs:785`).
- **Gegevens:** schrijft `uur`, `uur_week`; leest `tarief`, `gebruiker`, de functies `learning.op_stage` en `learning.urenkeurder`.
- **Toets:** `toets.mjs:453`, `toets.mjs:485` (opmerking), `toets.mjs:497` (eigen week), `toets.mjs:545` (tariefsnapshot, FIN-02).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/goedkeuren'`, `keurGoed`, `eigenVrij`, `keurderMag`, `TARIEF_SQL` | `uren.mjs:825`, `uren.mjs:782`, `uren.mjs:771`, `uren.mjs:774`, `uren.mjs:123` |
