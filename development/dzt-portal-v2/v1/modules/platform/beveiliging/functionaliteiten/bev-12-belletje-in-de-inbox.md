# BEV-12 Belletje in de inbox bij een treffer

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij treffers die nog niet gemeld zijn krijgt de eigenaar een regel in de inbox per melding; het team krijgt die regel alleen als de melding een klant met contract raakt.
- **Stand in v1:** schaduw: alleen in de stand `aan` (`beveiliging/bot.mjs:229-231`); met de beginwaarden gaat er geen belletje uit.
- **Wie:** ontvangers zijn de eigenaar en de actieve gebruikers met een rol die `werk.gebruiken` heeft, geen agent (`beveiliging/melding.mjs:44-45`, `beveiliging/bot.mjs:230`).
- **Schermen:** geen eigen scherm; de regel staat in de inbox met de soort `beveiliging`, de afzender "Securitybot" en een link naar `#beveiliging` in Service (`beveiliging/melding.mjs:48`). De inbox toont de soort als "Beveiligingsupdate" in de groep Systeem (`inbox/inbox.js:18`, `inbox/inbox.js:65`).
- **Routes, functie of taak:** geen route; `meldRonde` (`beveiliging/melding.mjs:41-55`) vanuit `beveiligingRonde` (`beveiliging/bot.mjs:231`); `belTitel` (`beveiliging/melding.mjs:34-38`); de databasefunctie `inbox_meld` (`migraties/1080-inbox.sql:25-29`).
- **Regels:**
  - Alleen treffers met de stand `nieuw` of `ticket` waarvan `gemeld` leeg is (`beveiliging/melding.mjs:42`).
  - Per melding één regel per persoon, met de sleutel `beveiliging:<melding>:<hoogste treffer-id>` (`beveiliging/melding.mjs:46-47`); `inbox_meld` slaat een tweede regel met dezelfde sleutel voor dezelfde persoon over (`migraties/1080-inbox.sql:29`).
  - De titel noemt de melding en de klant, of het aantal klanten met tussen haakjes hoeveel met contract; bij misbruik begint hij met "Misbruikt" (`beveiliging/melding.mjs:34-38`). Het team krijgt de variant die alleen de klanten met contract telt (`beveiliging/melding.mjs:50`).
  - Zonder gevonden eigenaar krijgt alleen het team een regel (`beveiliging/melding.mjs:48`, `beveiliging/bot.mjs:230`).
  - Na de ronde krijgen alle behandelde treffers `gemeld` (`beveiliging/melding.mjs:53`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `klant`, `werkitem`, `gebruiker`, `rol_permissie`; schrijft `inbox` (via `inbox_meld`) en `advisory_treffer.gemeld`.
- **Toets:** `beveiliging/toets.mjs:211-213` (schaduw: geen belletje), `beveiliging/toets.mjs:236-237`, `beveiliging/toets.mjs:263` (niet dubbel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `meldRonde`, `belTitel`, `perMelding`, `RIJEN` | `beveiliging/melding.mjs:41`, `beveiliging/melding.mjs:34`, `beveiliging/melding.mjs:31`, `beveiliging/melding.mjs:28` |
| De soort `beveiliging` in `inbox` | `migraties/1445-securitybot-melding.sql:19-26` |
| De kolom `gemeld` | `migraties/1445-securitybot-melding.sql:6` |
