# MLK-35 Zelf indelen vanuit Nog niet beoordeeld

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker deelt een mail zelf in als Doen, Beantwoorden, Afspraak of Documenteren. Er komt een werkitem en het gesprek wordt Todo voor hem.
- **Stand in v1:** aan (`mail/routes.mjs:688`). `[gecontroleerd]`.
- **Wie:** `editor` van de mailbox (`mail/werklijst.mjs:687-689`).
- **Schermen:** de werklijst, blok Nog niet beoordeeld (`app.js:5576-5611`, `app.js:5390`); na Beantwoorden of Afspraak vraagt het scherm een AI-concept op de achtergrond (`app.js:5599`).
- **Routes, functie of taak:** `POST /api/v1/threads/:id/werkitems` met `{ soort, expectedContentVersion, titel?, samenvatting? }` (`mail/routes.mjs:688`); `deelIn` (`mail/werklijst.mjs:682-707`).
- **Regels:** soort alleen `doen`, `antwoorden`, `afspraak`, `documenteren` (`mail/werklijst.mjs:682`, `mail/werklijst.mjs:684`). De versie moet de huidige zijn, anders 409 (`mail/werklijst.mjs:691`). Titel hooguit 200, samenvatting hooguit 400 tekens; Doen neemt zonder titel het onderwerp (`mail/werklijst.mjs:692-693`). Eén item per gesprek, versie en soort; een eerder `niet_nodig` of `zelf` gaat terug naar open (`mail/werklijst.mjs:694-696`). De keuze komt in `mail_bak_correcties` en het gesprek wordt Todo met bron `mens`, Klaar wordt gewist (`mail/werklijst.mjs:697-702`). Idempotent per sleutel (`mail/werklijst.mjs:690`).
- **Gegevens:** schrijft `mail_werkitem`, `mail_bak_correcties`, `mail_bak`, `operations`.
- **Toets:** `mail/toets.mjs:2088`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `deelIn` (werklijst), `SOORTEN` | `mail/werklijst.mjs:683`, `mail/werklijst.mjs:682` |
| `deelIn` (scherm), `INDELEN` | `app.js:5576`, `app.js:5390` |
