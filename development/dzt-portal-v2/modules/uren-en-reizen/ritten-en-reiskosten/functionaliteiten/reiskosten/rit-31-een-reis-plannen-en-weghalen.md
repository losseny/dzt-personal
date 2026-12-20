# RIT-31 Een reis plannen en weghalen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de projectleider of de eigenaar zet een verwachte reis met een geschat bedrag op het project, voor de prognose. Een geplande reis telt nooit als besteed.
- **Stand in v1:** aan; geen flag (`reiskosten.mjs:318-337`).
- **Wie:** zoals het vak: de projectleider en de eigenaar (`reiskosten.mjs:320`, `reiskosten.mjs:332`).
- **Schermen:** Werk, de tab Reiskosten: het blok Geplande reizen met Reis plannen en weghalen (`werk/scherm.js:3864-3870`, `werk/scherm.js:3933-3945`).
- **Routes, functie of taak:** `POST /api/projectreiskosten/:id/gepland` (`reiskosten.mjs:319`), `POST /api/projectreiskosten/:id/gepland-weg` (`reiskosten.mjs:331`).
- **Regels:**
  - Van en tot zijn datums, tot niet voor van (`reiskosten.mjs:321`).
  - Plaats 1 tot en met 120 tekens; geschatte kosten in hele centen tot elf cijfers; wie tot 200 en notitie tot 300 tekens (`reiskosten.mjs:322-325`).
  - Weghalen alleen een geplande reis van dit project; anders 404 (`reiskosten.mjs:333-334`).
  - In de rekening telt een geplande reis alleen zolang hij niet voorbij is (`reiskosten.mjs:247-248`, `reiskosten.mjs:254`).
  - Audit `reis_gepland.aangemaakt` en `reis_gepland.verwijderd` (`reiskosten.mjs:328`, `reiskosten.mjs:335`).
- **Gegevens:** schrijft `reis_gepland`.
- **Toets:** `reiskosten-toets.mjs:165-176` (de projectleider plant, een collega niet; prognose; rest).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectreiskosten/:id/gepland'`, `'POST /api/projectreiskosten/:id/gepland-weg'`, `geplandBlad` | `reiskosten.mjs:319`, `reiskosten.mjs:331`, `werk/scherm.js:3933` |
