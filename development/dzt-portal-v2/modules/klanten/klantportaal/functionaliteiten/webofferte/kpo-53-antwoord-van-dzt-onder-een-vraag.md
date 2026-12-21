# KPO-53 Een antwoord van DZT onder een vraag van de klant

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar schrijft op de kaart Webpagina in Sales een antwoord onder een opmerking van de klant; het staat op de pagina onder die vraag en hoort bij wat de klant accepteert.
- **Stand in v1:** aan; geen flag in de route.
- **Wie:** alleen de eigenaar (`webofferte/webofferte.mjs:285`).
- **Schermen:** Sales, kaart Webpagina (`sales/schermen.js:138`).
- **Routes, functie of taak:** `POST /api/offertes/:id/webantwoord` (`webofferte/webofferte.mjs:284-302`); `webVan` voor de lijst met vragen en antwoorden (`webofferte/webofferte.mjs:149-163`).
- **Regels:** tekst 1 tot 4000 tekens (`webofferte/webofferte.mjs:288`). Alleen onder een opmerking van de klant die zelf geen antwoord en niet intern is, op de lopende bundel (`webofferte/webofferte.mjs:289-293`). Niet als er een nieuwere versie is, niet als de versie niet uitgegeven is, niet na een akkoord van de klant: dan 409 (`webofferte/webofferte.mjs:294-297`). Append-only; de naam op de pagina is "DZ Technologies" (`webofferte/webofferte.mjs:298-299`). Audit `webofferte.antwoord` (`webofferte/webofferte.mjs:300`).
- **Gegevens:** schrijft `offerte_web_opmerking` (`antwoord_op`), `audit_event`.
- **Toets:** `webofferte/toets.mjs:160`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertes/:id/webantwoord'`, `webVan` | `webofferte/webofferte.mjs:284`, `webofferte/webofferte.mjs:149` |
