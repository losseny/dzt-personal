# CAR-26 Goedkeuren: de PDF op de klantkaart

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar keurt een gecontroleerd rapport goed. De PDF in huisstijl komt als document op de klantkaart en daarmee in My DZT; het Health Check-moment van de Care-reis gaat op klaar. Er gaat niets naar Gmail; de klaar-mail is een aparte knop (CAR-31), behalve met vanzelf versturen aan (CAR-32).
- **Stand in v1:** aan (`care/rapport.mjs:594-624`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; voor ieder ander 404 (`care/rapport.mjs:599`).
- **Schermen:** `/carerapport#<id>`, knop Goedkeuren bij stand `gecontroleerd`, met een vraag ter bevestiging (`care/rapport-scherm.js:154-155`).
- **Routes, functie of taak:** `POST /api/carerapporten/:id/goedkeuren` (`care/rapport.mjs:598`).
- **Regels:** de PDF wordt eerst gemaakt zonder slot op de rij; daarna op slot en moet `row_version` nog gelijk zijn (409) en de stand `gecontroleerd` (`care/rapport.mjs:600-606`). De poort opnieuw: 422 bij een fout (`care/rapport.mjs:607-608`). Het document: soort `rapport`, bron `care`, titel "Care-rapport" of "Care report" met de periode, de PDF, de SHA-256 en de HTML; bij dezelfde klant en dezelfde SHA wordt alleen de titel bijgewerkt (`care/rapport.mjs:609-612`). Audit `document.opgeslagen` en `care.rapport_goedgekeurd` (`care/rapport.mjs:613`, `care/rapport.mjs:617`). Het moment `health:<eerste dag na de periode>` gaat op klaar als het open of fout staat (`care/rapport.mjs:615-616`).
- **Gegevens:** schrijft `klant_document`, `care_rapport`, `care_moment`, `audit_event`; zie CAR-32 voor `care_mail`.
- **Toets:** `care/toets-rapport.mjs:193-199`.
- **Zekerheid:** `[gecontroleerd]`; `maakPdf` uit `factuur_pdf.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carerapporten/:id/goedkeuren'`, `rapportHtml` | `care/rapport.mjs:598`, `care/rapport.mjs:281` |
