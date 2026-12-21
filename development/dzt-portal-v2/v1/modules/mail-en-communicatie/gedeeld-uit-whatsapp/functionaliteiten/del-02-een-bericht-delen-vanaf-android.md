# DEL-02 Een bericht delen vanaf Android via de Werk-app

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op Android staat de geïnstalleerde Werk-app in het deelmenu. Delen opent de app met de gedeelde titel, tekst en link in het adres; de app legt de tekst als bericht neer en springt naar `#gedeeld`.
- **Stand in v1:** aan; geen flag in de code (`deel/routes.mjs:96-106`, `werk/scherm.js:4970-4983`). `[gecontroleerd]`.
- **Wie:** de eigenaar, met zijn gewone aanmelding (`deel/routes.mjs:99`). Voor een ander geeft de route 404 en toont de app de melding dat delen alleen voor de eigenaar is (`werk/scherm.js:4982`; de tekst noemt een naam, niet overgenomen).
- **Schermen:** de Werk-app (`/werk` op `app.` en `portal.`, `/` op `service.` en `projecten.`); na het delen `#gedeeld` (DEL-06).
- **Routes, functie of taak:** `POST /api/gedeeld` (`deel/routes.mjs:98-106`); `gedeeldeTekst` en `ontvangDelen` in `werk/scherm.js:4972-4983`; `share_target` in `werk/werk.webmanifest:16-20`; het manifest per adres in `server.mjs:1597-1602`.
- **Regels:**
  - Het manifest heeft `share_target` met `GET` naar `/werk` en de velden `title`, `text` en `url` (`werk/werk.webmanifest:16-20`). Op `service.` en `projecten.` zet de server `id`, `start_url`, `scope` en de `action` van `share_target` op `/` (`server.mjs:1597-1602`).
  - De app neemt `title`, `text` en `url` uit het adres, laat lege en dubbele waarden weg, laat een waarde weg die al in een andere staat, voegt ze samen met een regeleinde en kapt op 10000 tekens (`werk/scherm.js:4972-4976`).
  - `ontvangDelen` draait bij de start van de app (`werk/scherm.js:5054`). Pas na bewaren of in de wachtrij zetten verdwijnt de tekst uit het adres; lukt het niet, dan blijft `?text=` staan voor een herlaad (`werk/scherm.js:4980-4981`).
  - De server eist een string in `tekst` (400 `tekst ontbreekt`) en keurt hem met `tekstUit` als platte tekst: zonder NUL, getrimd, 1 tot 10000 tekens (`deel/routes.mjs:100`, `deel/routes.mjs:102`, `deel/kern.mjs:22-27`).
  - Anders dan bij DEL-01 is er geen controle op dezelfde tekst binnen een minuut (`deel/routes.mjs:102` tegenover `deel/routes.mjs:47-49`).
  - `gemaakt` is de tijd uit de wachtrij van het toestel als die er is, anders nu (`deel/routes.mjs:101-102`; zie DEL-03).
  - Audit `deel.nieuw` met alleen het id (`deel/routes.mjs:103`, `deel/toets.mjs:195-197`). Na de commit wekt `wekNa` de taak `deel` zodra de rij met status `wacht` zichtbaar is (`deel/routes.mjs:104`, `achtergrond.mjs:255-260`).
  - Het antwoord is `{ id }` (`deel/routes.mjs:105`); de app toont "Gedeeld; voorstel volgt" (`werk/scherm.js:4981`).
  - Ook op `portal.` werkt de route (`deel/toets.mjs:192-194`).
- **Gegevens:** schrijft `deelbericht`, `audit_event`.
- **Toets:** `deel/toets.mjs:182-198`; het manifest in `werk/toets.mjs:976-980` en `werk/toets-offline.mjs:196-197`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/gedeeld'` | `deel/routes.mjs:98` |
| `gedeeldeTekst`, `ontvangDelen` | `werk/scherm.js:4972`, `werk/scherm.js:4977` |
| `share_target` | `werk/werk.webmanifest:16` |
| Het manifest per adres | `server.mjs:1598` |
