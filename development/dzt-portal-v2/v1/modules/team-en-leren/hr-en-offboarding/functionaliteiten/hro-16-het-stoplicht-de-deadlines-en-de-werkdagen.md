# HRO-16 Het stoplicht, de deadlines en de werkdagen

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uit het model rekent de server op de dag van vandaag (Amsterdam) een stoplicht (groen, oranje of rood) met redenen, drie deadlines met het aantal producten dat voldoet, de werkdagen tot de laatste werkdag, de open taken van de lopende week en de blokkades.
- **Stand in v1:** aan.
- **Wie:** het systeem; de eigenaar ziet de uitkomst.
- **Schermen:** Command `#offboarding`: de kaarten Stand en Deadlines (`offboarding/scherm.js:83-93`, `offboarding/scherm.js:103-111`).
- **Routes, functie of taak:** `beeld` (`offboarding/kern.mjs:161-191`), aangeroepen in `GET /api/offboarding` (`offboarding/routes.mjs:78`).
- **Regels:**
  - Drie deadlines: 6 november 2026 en 15 november 2026 op de kolom Code in GitHub; de laatste werkdag op de kolom Afgetekend (`offboarding/kern.mjs:28-32`).
  - Een product voldoet als elke genoemde kolom `ja` of `nvt` is (`offboarding/kern.mjs:163`); een cel mag tekst achter het woord hebben (`offboarding/kern.mjs:150-153`).
  - Rood: een deadline is voorbij en niet elk product voldoet, of een taak uit een voorbije week staat open (`offboarding/kern.mjs:173-174`).
  - Oranje: van donderdag tot en met zondag staat meer dan de helft van de taken van de lopende week open (`offboarding/kern.mjs:175-178`).
  - Anders groen (`offboarding/kern.mjs:179`).
  - Na de laatste werkdag: afgerond, geen stoplicht, geen redenen, geen werkdagen, geen blokkades (`offboarding/kern.mjs:162`, `offboarding/kern.mjs:179-185`).
  - Werkdagen met `werkdagenTussen` uit `mail/stil.mjs` (`offboarding/kern.mjs:13`, `offboarding/kern.mjs:182`).
  - Het logboek nieuwste eerst; een regel zonder datum houdt de plaats van de regel erboven (`offboarding/kern.mjs:187-189`).
- **Gegevens:** geen.
- **Toets:** `offboarding/toets.mjs:94-128` (groen, oranje, rood en afgerond op vaste dagen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DEADLINES`, `waarde`, `beeld` | `offboarding/kern.mjs:28`, `offboarding/kern.mjs:150`, `offboarding/kern.mjs:161` |
