# SCH-45 De vaste opmaak van het document

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server maakt van de blokken één A4-document met een vaste opbouw: briefhoofd, omslag, cijfers, samenvatting, secties, bronnen en voettekst. De aanvrager levert geen HTML, CSS of kleur.
- **Stand in v1:** aan als deel van SCH-43; geen eigen flag (`huisstijl/document.mjs:206`). `[gecontroleerd]`.
- **Wie:** geen eigen recht.
- **Schermen:** geen scherm; het resultaat is de PDF.
- **Routes, functie of taak:** geen eigen route. `documentHtml(d, { css, fonts, logo, vandaag })` (`huisstijl/document.mjs:206-248`), `blokHtml` (`huisstijl/document.mjs:181-198`), `badgeSoort` (`huisstijl/document.mjs:31-38`), `datumLang` (`huisstijl/document.mjs:200`).
- **Regels:** alle tekst wordt ge-escaped; alleen `**vet**` wordt vet (`huisstijl/document.mjs:166`). Een regel die met `-`, `•` of `*` begint wordt een opsomming (`huisstijl/document.mjs:171`). De taal is Nederlands of Engels en bepaalt de vaste woorden en de datum (`huisstijl/document.mjs:25-28`, `huisstijl/document.mjs:207-209`). Het briefhoofd toont de soort, de versie, de datum en de stand: intern bij de lezer intern, anders vertrouwelijk (`huisstijl/document.mjs:210`, `huisstijl/document.mjs:238`). Zonder datum geldt vandaag (`huisstijl/document.mjs:209`). De eerste cijfertegel krijgt het accent; een raming krijgt het woord raming (`huisstijl/document.mjs:242`). De bronnen van de cijfers staan onderaan (`huisstijl/document.mjs:212`, `huisstijl/document.mjs:245`). In een tabel is een kolom een getalkolom als elke gevulde cel een getal of bedrag is; die staat rechts uitgelijnd (`huisstijl/document.mjs:179`, `huisstijl/document.mjs:191`). In de `badge_kolom` en bij de stand van een fase kiest een badge zijn kleur op het eerste woord (`huisstijl/document.mjs:31-38`, `huisstijl/document.mjs:178`, `huisstijl/document.mjs:194`). De pagina is A4 met een marge van 14 mm (`huisstijl/document.mjs:233`).
- **Gegevens:** geen.
- **Toets:** `huisstijl/toets.mjs:84`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `documentHtml` | `huisstijl/document.mjs:206` |
| `blokHtml`, `alinea`, `inl` | `huisstijl/document.mjs:181`, `huisstijl/document.mjs:167`, `huisstijl/document.mjs:166` |
| `badgeSoort` | `huisstijl/document.mjs:31` |
