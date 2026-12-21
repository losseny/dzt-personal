# MLW-08 Dagbudgetten en pauze van de denk-taken

**Module:** [Mail-weging-en-concepten](../../mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke denk-taak van deze module telt haar aanroepen per Amsterdamse dag en stopt bij een vast maximum. Bij een fout van het model pauzeert de weging een half uur.
- **Stand in v1:** aan; vaste waarden in de code. `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm; de stand staat in het script `scripts/mail.mjs` (`scripts/mail.mjs:185-194`).
- **Routes, functie of taak:** de tellers in `mail_weging_dag`: `aanroepen`, `threads`, `fouten`, `vergeten` (weging), `concepten`, `wachten` (`migraties/113-mail-weging.sql:13-18`, `migraties/114-mail-ai-concepten.sql:14`, `migraties/116-mail-gevraagd-wachten.sql:10`, `migraties/128-mail-vergeten.sql:6`). De samenvatting telt in haar eigen tabel (MLW-42).
- **Regels:**
  - Weging: `DAG_MAX` = 100 aanroepen (`mail/weging.mjs:58`, `mail/weging.mjs:348`); een fout geeft `pauzeTot` = nu plus 30 minuten (`mail/weging.mjs:450`).
  - Concepten: `DAG_MAX` = 50 (`mail/concepten-ai.mjs:22`), gedeeld door de conceptronde, op verzoek, de herinnering, de afsluiting en Pas aan (`mail/concepten-ai.mjs:196`, `mail/concepten-ai.mjs:386`, `mail/concepten-ai.mjs:410`, `mail/concepten-ai.mjs:481`, `mail/stapel.mjs:238-239`). Een limiet, login of ontbrekende CLI geeft de plek terug (`mail/concepten-ai.mjs:67-68`, `mail/stapel.mjs:245`).
  - Wachten: `DAG_MAX` = 6 aanroepen (`mail/wachten.mjs:16`, `mail/wachten.mjs:64`); dezelfde teruggave (`mail/wachten.mjs:105-106`).
  - Samenvatting: `DAG_MAX` = 300 (MLW-42).
  - De pauze staat in het geheugen van het proces (`mail/weging.mjs:338`).
- **Gegevens:** `mail_weging_dag`.
- **Toets:** `mail/toets.mjs:656`, `mail/toets.mjs:1555` (AI-concepten).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De budgetten en `geefTerug` | `mail/weging.mjs:58`, `mail/concepten-ai.mjs:22`, `mail/concepten-ai.mjs:67`, `mail/wachten.mjs:16` |
