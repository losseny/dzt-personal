# Harvest en overstap: verschillen tussen documentatie en code

**Module:** [Harvest en overstap](harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `docs/overstap-2027.md:23-27`: de laatste Harvest-import op 31 december of 1 januari | De laatste import liep volgens de code op 28 november 2026 om 07:00, waarna de sleutel weg is (`scripts/harvest-afkoppelen.mjs:2-8`, `overstap.mjs:51`, `overstap.mjs:54`); de overstapcheck is klaar vanaf een laatste datum op of na 26 november 2026 (`overstap.mjs:54`) |
| `docs/overstap-2027.md:30` en `CLAUDE.md:37-38`: de eerste factuur van het portaal wordt 202701 | Eén doorlopende teller die na het hoogste Harvest-nummer verdergaat (`facturen.mjs:520-524`, `migraties/1317-harvest-facturen.sql:5-6`); de toets verwacht 202707 na Harvest-nummer 202706 (`toets.mjs:672`) |
| `docs/overstap-2027.md:46-48`: een 2026-factuur die in 2027 betaald wordt, zet je in Harvest op betaald en daarna draai je de import nog eens | Betaald zetten gebeurt in het portaal in eigen kolommen die de import niet overschrijft (`migraties/1375-harvest-betaald-portaal.sql:1-4`, `harvest.mjs:214`); na het afkoppelen is er geen sleutel voor de import (`scripts/harvest-afkoppelen.mjs:41-43`) |
| `CLAUDE.md:674`: Financiën leest de Harvest-facturen live met de importsleutel en tien minuten geheugen | `harvest()` leest het eigen archief (`server.mjs:1753-1757`, `harvest.mjs:211-219`) |
| `CLAUDE.md:909`: uren komen tot 1 januari 2027 uit Harvest | Na 28 november 2026 leest niets meer uit Harvest volgens `scripts/harvest-afkoppelen.mjs:7-8` |
| `docs/overstap-2027.md:3`: de stand staat in Beheer › "Overstap 1 januari 2027" | Het blok staat in Instellingen › Accounts & bedrijf (`app.js:2900`, `app.js:3127`); `#beheer` stuurt daarheen door (`app.js:386-388`) |
| `docs/overstap-2027.md:28-29`: de schakelaar `DZT_UREN_MEESCHRIJVEN` | Niet gevonden in de `.mjs`- en `.js`-bestanden van de repo `[alleen documentatie]` |
| Commentaar `harvest.mjs:112-113`: een project dat per persoon of zonder tarief rekent, blijft open in de overstapcheck | Het punt `tarief` toont alleen actieve, factureerbare projecten op `nacalculatie` of `care` met factureerbare uren in de laatste 120 dagen (`overstap.mjs:34-38`) |
| Uitleg `overstap.mjs:39`: "laatste 4 maanden" | De query telt de laatste 120 dagen (`overstap.mjs:36`) |
| Commentaar `harvest.mjs:3`: tijdens de proefmaand kan de import elke dag | Er is geen geplande import van uren in de server; alleen de opdrachtregel en het afkoppelscript roepen `importeer` aan (`harvest.mjs:204`, `scripts/harvest-afkoppelen.mjs:28`) |

Niet als verschil gevonden: de rol alleen de eerste keer (`CLAUDE.md:142-144`, `harvest.mjs:71-74`), vergrendelde uren alleen via de import (`CLAUDE.md:158-159`, `migraties/007-rechten-runtime-rol.sql:19-26`), Harvest alleen lezen (`CLAUDE.md:166`, `harvest.mjs:4`), een vaste week ook voor de import (`CLAUDE.md:202`, `harvest.mjs:128-134`).
