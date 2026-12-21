# Bedrijf: verschillen tussen documentatie en code

**Module:** [Bedrijf](bedrijf.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:3258`: "de 26 leveranciers uit Vendors" | De code telt niet en noemt geen aantal: elke pagina onder de Vendors-database met een titel die niet `DELETED` is, wordt een leverancier (`bedrijf/bedrijf.mjs:50`, `bedrijf/bedrijf.mjs:53`). Het aantal hangt af van het archief `[onbekend]` |
| `CLAUDE.md:3257` en `bedrijf/bedrijf.mjs:4`: `bedrijf_gegeven` wordt "één keer" gevuld uit `notion_archief` | De import kan opnieuw draaien en vervangt dan alles (`bedrijf/bedrijf.mjs:5`, `bedrijf/bedrijf.mjs:70-72`); de toets draait haar twee keer (`bedrijf/toets.mjs:63`) |
| `bedrijf/bedrijf.mjs:6` en `CLAUDE.md:3254`: de tab Bedrijf op `/sales` "op het portaal" | De route en de pagina werken ook in Command voor de eigenaar; de toets vraagt beide (`bedrijf/toets.mjs:82-84`). `CLAUDE.md:3255` noemt Command alleen bij wie 404 krijgt |
| `migraties/1250-bedrijfsgegevens.sql:3-4`: registratie, adres, contact en bank leest de pagina live uit Beheer | Uit het archief komen ook rijen in de rubrieken registratie, adres en contact: rechtsvorm, SBB-nummer, vorig adres, contactpersoon (`bedrijf/bedrijf.mjs:33-39`). `CLAUDE.md:3257` noemt die wel |
| `portaal/portaal.js:1935`: de kaart beschrijft de pagina als "KvK, btw, bank en adres op offertes en facturen" | De pagina toont meer (contracten, leveranciers, adviseurs, overig) en wijzigt niets; wijzigen gebeurt in Beheer (`bedrijf/bedrijf.mjs:86-87`, `sales/sales.js:97`) |
| `docs/handboek/moduleoverzicht.md:96`: "het bedrijfsoverzicht van DZ Technologies" | Komt overeen; geen verschil gevonden |
