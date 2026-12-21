# MLW-27 Schaduwmeting met een lichter model

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** hetzelfde gesprek gaat ook naar Haiku met dezelfde prompt en keuring. De uitkomst, de duur en de tekst worden alleen bewaard om te vergelijken; er komt nooit een concept van.
- **Stand in v1:** achter de flag `mail.concepten.schaduw` (beginwaarde false, `migraties/135-mail-concepten-stapel.sql:25-27`; `mail/concepten-ai.mjs:337`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `schaduw` (`mail/concepten-ai.mjs:336-344`), op de achtergrond vanuit `schrijf` (`mail/concepten-ai.mjs:328-329`).
- **Regels:** telt niet in het dagbudget (`mail/concepten-ai.mjs:335`); Haiku met 3 minuten (`mail/concepten-ai.mjs:336`); een fout wordt een vaste code (`mail/concepten-ai.mjs:340`); één rij per gesprek, versie en model (`migraties/135-mail-concepten-stapel.sql:15-24`).
- **Gegevens:** schrijft `mail_concept_schaduw`.
- **Toets:** geen toets gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `schaduw` | `mail/concepten-ai.mjs:336` |
