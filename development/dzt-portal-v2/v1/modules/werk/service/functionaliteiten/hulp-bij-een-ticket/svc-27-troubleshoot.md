# SVC-27 Troubleshoot

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kort gesprek met de assistent over één ticket. Per vraag: eerst de kennisbank en de apparatenlijst van het project, dan redeneren en alleen als het helpt één neutrale zoekvraag op internet. Het gesprek blijft intern bij het ticket.
- **Stand in v1:** achter de instelling `troubleshoot` met de standen uit, eigenaar en team; beginwaarde `eigenaar` (`migraties/1336-troubleshoot.sql:24`, `werk/troubleshoot.mjs:28`, `werk/troubleshoot.mjs:145-146`). `[gecontroleerd]`.
- **Wie:** stand `team`: wie het ticket mag zien; stand `eigenaar`: alleen de eigenaar. Nooit de agent, partner of marketing (`werk/troubleshoot.mjs:144`). Een stagiair alleen op zijn eigen ticket, via het gewone detail (`werk/troubleshoot.mjs:147`).
- **Schermen:** het blok Troubleshoot in het detail; zonder toegang verdwijnt het; zolang een vraag bezig is, kijkt het elke vier seconden (`werk/scherm.js:1308-1349`).
- **Routes, functie of taak:** `GET /api/werk/:id/troubleshoot` (`werk/troubleshoot.mjs:238-241`), `POST /api/werk/:id/troubleshoot` (`werk/troubleshoot.mjs:243-261`); het antwoord komt buiten het verzoek (`beantwoord`, `werk/troubleshoot.mjs:159-235`). Model: de CLI zonder gereedschap, `sonnet`, drie minuten; zoeken via de onderzoeker van het Kantoor (`werk/troubleshoot.mjs:139-140`).
- **Regels:** vraag 4 tot 1000 tekens, geen andere velden (`werk/troubleshoot.mjs:245-247`). Hooguit 30 vragen per persoon per dag; een mislukte telt mee (`werk/troubleshoot.mjs:29`, `werk/troubleshoot.mjs:249-250`). Eén vraag tegelijk per ticket; een vraag die langer dan 15 minuten bezig is, telt als fout `timeout` (`werk/troubleshoot.mjs:31`, `werk/troubleshoot.mjs:251-255`). Uit de documentatie alleen soort, naam, merk, model, dek en stand, nooit login, wachtwoord, IP, notitie of de soort toegang (`werk/troubleshoot.mjs:171-172`). Wachtwoorden en tokens in de tekst worden weggehaald (`werk/troubleshoot.mjs:41-42`, `werk/troubleshoot.mjs:181-184`). Het privacyfilter staat hier altijd aan; de codes gaan in het antwoord terug (`werk/troubleshoot.mjs:190-195`). Tekst die op een opdracht aan de AI lijkt, wordt gemeld als waarschuwing (`werk/troubleshoot.mjs:37-38`, `werk/troubleshoot.mjs:185-186`). De zoekvraag wordt gekeurd: geen code, IP, domein, hostnaam of klant (`werk/troubleshoot.mjs:52-60`, `werk/troubleshoot.mjs:203-208`); de onderzoeker krijgt alleen die vraag (`werk/troubleshoot.mjs:114-117`, `werk/troubleshoot.mjs:211`). Het antwoord: 20 tot 6000 tekens, geen wachtwoord of token, links alleen uit de zoekresultaten (`werk/troubleshoot.mjs:63-73`). Label kennisbank, redenering of internet; een antwoord zonder bronnummer heet redenering (`werk/troubleshoot.mjs:200`, `werk/troubleshoot.mjs:230`). Audit `werkitem.troubleshoot` (`werk/troubleshoot.mjs:258`). De duim onder een antwoord gaat naar Vraag DZT (`werk/scherm.js:1269-1274`).
- **Gegevens:** schrijft `werk_troubleshoot`; leest `instelling`, `kennis_item`, `projectdoc`, `klant`.
- **Toets:** `werk/toets-troubleshoot.mjs`.
- **Zekerheid:** `[gecontroleerd]`; `privacyfilter.mjs` en de onderzoeker zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakTroubleshootRoutes`, `poort`, `beantwoord` | `werk/troubleshoot.mjs:138`, `werk/troubleshoot.mjs:143`, `werk/troubleshoot.mjs:159` |
| `zoekvraagFout`, `keurAntwoord`, `injectieIn`, `zonderGeheim` | `werk/troubleshoot.mjs:52`, `werk/troubleshoot.mjs:63`, `werk/troubleshoot.mjs:38`, `werk/troubleshoot.mjs:42` |
| `denkPrompt`, `internetPrompt`, `zoekPrompt` | `werk/troubleshoot.mjs:89`, `werk/troubleshoot.mjs:103`, `werk/troubleshoot.mjs:114` |
| `troubleshootKaart` | `werk/scherm.js:1308` |
