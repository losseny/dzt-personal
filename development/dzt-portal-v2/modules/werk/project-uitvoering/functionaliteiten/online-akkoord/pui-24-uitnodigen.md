# PUI-24 Uitnodigen voor het online akkoord

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na afronden zonder handtekening nodigt de eigenaar iemand van de klant uit om online akkoord te geven; hij typt het adres zelf en kiest namens welke klant.
- **Stand in v1:** alleen de eigenaar; de uitnodiging wordt altijd vastgelegd, de mail gaat alleen weg met de flag `oplevering.akkoord.mail` (beginwaarde false, `migraties/1290-oplevering-akkoord.sql:64-66`). `[gecontroleerd]`.
- **Wie:** de eigenaar; ieder ander 404 (`oplevering/akkoord.mjs:59`, `oplevering/akkoord.mjs:111`, `oplevering/akkoord.mjs:123`).
- **Schermen:** het vak Online akkoord onder Afgerond op `/oplevering`, alleen bij een afronding zonder handtekening en zonder akkoord (`oplevering/scherm.js:36-60`, `oplevering/scherm.js:130`). Met de mail uit zegt het vak dat er niets weggaat (`oplevering/scherm.js:47`).
- **Routes, functie of taak:** `GET /api/oplevering/:id/uitnodigingen` (`oplevering/akkoord.mjs:110-120`), `POST /api/oplevering/:id/uitnodigen` (`oplevering/akkoord.mjs:122-140`).
- **Regels:**
  - Lezen geeft of uitnodigen kan, de klanten namens wie (de klant van het project en de integrators via `project.via_klant_id` of `klant.via_klant_id`), de uitnodigingen van deze afronding met de stand van de laatste mail, het akkoord en of de mail aan staat (`oplevering/akkoord.mjs:112-119`).
  - Uitnodigen: alleen na afronden zonder handtekening, zonder bestaand akkoord, met een geldig adres van hooguit 200 tekens, namens een van die klanten, hooguit 10 uitnodigingen per project per dag (429) (`oplevering/akkoord.mjs:127-131`, `oplevering/akkoord.mjs:25`, `oplevering/akkoord.mjs:29`).
  - Het token is 32 willekeurige bytes; alleen de sha256 staat in de database; de link heeft het token na `#`; 30 dagen geldig (`oplevering/akkoord.mjs:132-134`, `oplevering/akkoord.mjs:138`, `oplevering/akkoord.mjs:25`).
  - De mail gaat na het antwoord (PUI-27) (`oplevering/akkoord.mjs:136-138`).
  - Audit `oplevering.uitnodiging` met alleen ids (`oplevering/akkoord.mjs:135`).
- **Gegevens:** schrijft `oplevering_uitnodiging`; leest `oplevering`, `project`, `klant`, `oplevering_mail`, `oplevering_akkoord`.
- **Toets:** `oplevering/toets.mjs:259`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/oplevering/:id/uitnodigingen'`, `'POST /api/oplevering/:id/uitnodigen'` | `oplevering/akkoord.mjs:110`, `oplevering/akkoord.mjs:122` |
| `akkoordVak` | `oplevering/scherm.js:36` |
