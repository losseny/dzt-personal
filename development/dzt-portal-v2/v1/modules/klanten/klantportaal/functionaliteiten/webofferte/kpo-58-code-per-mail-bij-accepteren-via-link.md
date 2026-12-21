# KPO-58 Een code per mail bij accepteren via een persoonlijke link

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie via een link accepteert, krijgt eerst een code van zes cijfers per mail op het adres van de link; met die code volgt het besluit. Kijken en opmerkingen blijven zonder code.
- **Stand in v1:** achter de flag `offertelink.mail` (false, `migraties/1322-offerte-link-code.sql:24-26`). Uit = een rij `schaduw`, geen code; de pagina zegt dat accepteren via de link nu niet kan (`webofferte/linkcode.mjs:64`, `webofferte/webofferte.mjs:432`).
- **Wie:** een linkgast.
- **Schermen:** de pagina, veld `#codeblok` in het sjabloon (`webofferte/sjabloon.mjs:60`, `webofferte/sjabloon.mjs:95`).
- **Routes, functie of taak:** `POST .../api/accept` met `kind: 'accept'` als gast (`webofferte/webofferte.mjs:428-439`); `maakLinkCode` met `vraag` en `keur` (`webofferte/linkcode.mjs:49-98`).
- **Regels:** zonder code: 202 `{ stap: 'code' }` en de mail na het antwoord (`webofferte/webofferte.mjs:430-437`, `webofferte/webofferte.mjs:482`). Hooguit 3 mails per uur per link (`webofferte/linkcode.mjs:21`, `webofferte/linkcode.mjs:61-62`). De code: 10 minuten, één keer, hooguit 5 foute pogingen; een nieuwe vervangt de vorige (`webofferte/linkcode.mjs:65-67`, `webofferte/linkcode.mjs:85-96`). Na 10 foute codes in 24 uur per link dicht tot de volgende dag (`webofferte/linkcode.mjs:63`, `webofferte/linkcode.mjs:88`). Een foute code geeft 400 zonder throw, zodat de poging blijft staan (`webofferte/webofferte.mjs:438`). Het adres komt uit `offerte_link`, opnieuw gelezen bij verzenden (`webofferte/linkcode.mjs:46`, `webofferte/linkcode.mjs:75-76`). Tekst in het Nederlands of Engels naar de taal van de offerte, standaard Nederlands (`webofferte/linkcode.mjs:25-44`, `webofferte/linkcode.mjs:69`). In `offerte_link_mail` alleen id, stand en een korte reden (`webofferte/linkcode.mjs:13`, `webofferte/linkcode.mjs:70`).
- **Gegevens:** schrijft `offerte_link_code`, `offerte_link_mail`, `inlog_fout`; leest `offerte_link`, `offerte`, `feature_flag`.
- **Toets:** `webofferte/toets.mjs:294` (blok van de link; welke regels de code dekken `[onbekend]`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakLinkCode`, `vraag`, `keur`, `TEKST` | `webofferte/linkcode.mjs:49`, `:57`, `:85`, `:25` |
