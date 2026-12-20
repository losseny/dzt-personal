# UIT-14 Eigen lokale dumps van de privéschema's

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke back-up maakt de code naast de bedrijfsdump drie aparte dumps van de schema's `personal_fit`, `personal_verbouwing` en `personal_groei`. Die blijven in de dagmap op de machine en gaan niet naar Drive.
- **Stand in v1:** aan, als deel van elke back-up.
- **Wie:** geen gebruiker; deel van `doe`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; `backup.mjs:141-160`.
- **Regels:**
  - De bedrijfsdump sluit de drie schema's uit (`backup.mjs:136`).
  - Elke eigen dump draait met `--enable-row-security` en met de eigenaar als context via `PGOPTIONS` (`fit.owner_id`, `verbouwing.owner_id`, `groei.owner_id`); tijdslimiet 5 minuten elk (`backup.mjs:143-145`, `backup.mjs:150-152`, `backup.mjs:157-159`).
  - De context is een e-mailadres dat hard in de code staat (`backup.mjs:24`; namen niet overgenomen).
  - Mislukt een eigen dump, dan staat `mislukt: ...` in `laatste.json` onder `fit`, `verbouwing` of `groei`; de bedrijfsdump blijft geldig (`backup.mjs:146`, `backup.mjs:153`, `backup.mjs:160`, `backup.mjs:169`).
  - Alleen `dzt_uren.dump` gaat naar Drive (`backup.mjs:170`).
  - De grootte in `laatste.json` is de som van alle bestanden in de dagmap (`backup.mjs:165-166`).
- **Gegevens:** leest de drie schema's; de inhoud is niet beschreven (module Privé).
- **Toets:** `fit/toets.mjs:109`, `groei/toets.mjs:575` (roepen `maakBackup` aan; wat ze precies beweren is niet gelezen `[onbekend]`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De drie eigen dumps | `backup.mjs:141-160` |
| `FIT_EIGENAAR` | `backup.mjs:24` |
