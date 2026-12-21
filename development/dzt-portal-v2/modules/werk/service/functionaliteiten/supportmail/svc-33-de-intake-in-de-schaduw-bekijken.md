# SVC-33 De intake in de schaduw bekijken

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laatste 50 berichten uit de supportmailbox met wat de intake ermee deed of in de schaduw zou doen, om dat naast Linear te leggen.
- **Stand in v1:** achter `werk`. `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`; een stagiair niet (`werk/support.mjs:356-359`).
- **Schermen:** het ingeklapte vak Intake supportmailbox (schaduw) onder Tickets (`werk/scherm.js:491`, `werk/scherm.js:582-596`).
- **Routes, functie of taak:** `GET /api/werkintake` (`werk/support.mjs:358-364`).
- **Regels:** de laatste 50 op tijd van beoordelen; onderwerp hooguit 300 en afzender hooguit 200 tekens (`werk/support.mjs:360-363`). Het antwoord geeft de stand aan, schaduw of uit (`werk/support.mjs:35`, `werk/support.mjs:363`). In de schaduw staat er "zou wordt ticket" bij een ticket (`werk/scherm.js:591`).
- **Gegevens:** leest `werk_mail_in`, `support_bericht`, `werkitem`.
- **Toets:** `werk/toets-a.mjs` `[onbekend]` welk blok.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/werkintake'`, `intakeStand` | `werk/support.mjs:358`, `werk/support.mjs:35` |
| `intakeDeel` | `werk/scherm.js:585` |
