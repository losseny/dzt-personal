# SVC-30 Ruis herkennen

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bepalen of een inkomend bericht een storing, een Care-melding of ruis is in plaats van een klantvraag. Ruis is: een bounce, een automatisch antwoord, een alarmmelding, een nieuwsbrief of systeemmail.
- **Stand in v1:** aan, als deel van de intake (SVC-29) en de brug (SVC-57). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** de merker staat in Overig op support en in de intake (`werk/scherm.js:567`, `werk/scherm.js:592`).
- **Routes, functie of taak:** `nieuwBericht` (`werk/support.mjs:177-185`), `ruisVan` (`werk/support.mjs:96-106`), `systeemmail` (`werk/support.mjs:78-91`); `herkenRuis` en `herkenBulk` uit `triage/` (`werk/support.mjs:19-20`).
- **Regels:** een monitoringmail is altijd ruis met merker `storing`; met `werk.storing` aan gaat hij als melding naar het apparaat (`werk/support.mjs:177-179`). Een Care-melding ("Care Services expiring soon") gaat naar de licentielijst (`werk/support.mjs:180-182`). Alles van de eigen AI-leverancier is systeemmail (`werk/support.mjs:93-97`). Met een bijlage nooit ruis, behalve systeemmail op het onderwerp (`werk/support.mjs:98`). Daarna bounce, automatisch antwoord (de lijst van DZT Mail), de arm/disarm-zeef, de nieuwsbriefzeef en de lijst systeemmail op onderwerp (`werk/support.mjs:99-105`). De lijst `SYSTEEM` heeft onderwerpregels voor inlogcodes, bonnen, reclame, eigen rapporten van Neryx en verlopende sleutels (`werk/support.mjs:78-90`). Een klantnaam en adressen staan hard in de zeven (`triage/triagezeef.mjs:13-14`, `triage/triagezeef.mjs:50`; namen niet overgenomen).
- **Gegevens:** geen eigen tabel; de uitkomst gaat naar `werk_ruis` en `werk_mail_in`.
- **Toets:** `werk/toets-a.mjs` (ruis); `triage/toets.mjs` (de zeven).
- **Zekerheid:** `[gecontroleerd]`; `careMeldingUit` en `AUTOMATISCH` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ruisVan`, `systeemmail`, `SYSTEEM`, `BOUNCE` | `werk/support.mjs:96`, `werk/support.mjs:91`, `werk/support.mjs:78`, `werk/support.mjs:72` |
| `herkenRuis`, `herkenBulk` | `triage/triagezeef.mjs:84`, `triage/bulkmail.mjs:187` |
