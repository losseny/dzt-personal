# CAR-15 De Care-reis op de klantkaart

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klantkaart staat per contract van de klant wat er gebeurde en wat er de komende 90 dagen komt, met per moment de stand: gedaan, wacht, schaduw, fout, komt of niet gezet. Onder hetzelfde blok staan de Care-rapporten (CAR-21).
- **Stand in v1:** aan (`care.mjs:197-223`, `app.js:9012-9025`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`care.mjs:199`); het blok verschijnt alleen met dat recht en als de klant contracten heeft (`app.js:9013`).
- **Schermen:** Command, klantkaart, ingeklapt blok Care-reis met het aantal open momenten in de kop; de laatste 14 momenten per contract (`app.js:9014-9025`). Zonder contactadres een regel dat de welkomstmail nergens heen kan (`app.js:9019`). Op de host van het portaal staat `/api/carereis` niet in de lijsten (`server.mjs:267`, `server.mjs:281-300`).
- **Routes, functie of taak:** `GET /api/carereis?klant=<id>` (`care.mjs:198`).
- **Regels:** een klant-id is nodig (`care.mjs:200-201`). De kalender (CAR-10) loopt tot 90 dagen na vandaag (`care.mjs:202`). De momenten van alle contracten komen uit één query (`care.mjs:208-212`). Zonder rij is de stand `komt` als het moment na vandaag ligt, anders `gemist` (`care.mjs:217`). `heeft_contact` zegt alleen of er een adres is; het adres zelf gaat niet mee (`care.mjs:204`, `care.mjs:220`).
- **Gegevens:** leest `care_contract`, `care_moment`.
- **Toets:** `care/toets.mjs:147`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/carereis'` | `care.mjs:198` |
| `tekenReis` op de klantkaart | `app.js:9014` |
