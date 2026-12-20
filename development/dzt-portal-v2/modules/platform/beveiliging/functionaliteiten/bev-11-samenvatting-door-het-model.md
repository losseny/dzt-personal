# BEV-11 Samenvatting van een melding door het model

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het systeem laat een taalmodel een melding die een klant raakt samenvatten in hooguit drie korte zinnen voor een technicus. De lijst toont de samenvatting met de aanduiding "(AI)".
- **Stand in v1:** aan, zonder vlag: `tekstRonde` kijkt niet naar de stand van de bot (`beveiliging/bot.mjs:206-219`, `server.mjs:2199`).
- **Wie:** niemand; een achtergrondtaak van de soort `ai` (`achtergrond.mjs:47`).
- **Schermen:** geen eigen scherm; de tekst staat op de kaart in de lijst (`werk/scherm.js:1421`).
- **Routes, functie of taak:** geen route; de taak `beveiliging-tekst` (`server.mjs:2199`); `tekstRonde` (`beveiliging/bot.mjs:206-219`). De vraag gaat via `vraagClaudeCli` met het model `sonnet` en een tijdslimiet van 3 minuten (`server.mjs:2199`).
- **Regels:**
  - Alleen meldingen zonder samenvatting, met een omschrijving en met minstens één treffer; misbruikt eerst; hooguit `TEKST_MAX` (5) per ronde (`beveiliging/bot.mjs:21`, `beveiliging/bot.mjs:207-208`).
  - Naar het model gaan alleen de titel en de eerste 3000 tekens van de openbare omschrijving (`beveiliging/bot.mjs:212`).
  - Het antwoord wordt platgeslagen tot één regel en afgekapt op 700 tekens (`beveiliging/bot.mjs:214`).
  - Schrijven alleen als er nog geen samenvatting staat (`beveiliging/bot.mjs:215`). Een bestaande samenvatting wordt niet vernieuwd als de melding verandert.
  - Een fout bij één melding wordt overgeslagen; de volgende ronde probeert opnieuw (`beveiliging/bot.mjs:216`).
  - De uitkomst van de ronde is `niets`, `ok` of `fout` (`beveiliging/bot.mjs:209`, `beveiliging/bot.mjs:218`).
- **Gegevens:** leest `advisory`, `advisory_treffer`; schrijft `advisory.samenvatting`.
- **Toets:** `beveiliging/toets.mjs:347-351`.
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeCli` (`mail/weging.mjs`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tekstRonde`, `TEKST_MAX` | `beveiliging/bot.mjs:206`, `beveiliging/bot.mjs:21` |
| De taak `beveiliging-tekst` | `server.mjs:2199` |
| De kolom `advisory.samenvatting` | `migraties/1435-securitybot.sql:20` |
