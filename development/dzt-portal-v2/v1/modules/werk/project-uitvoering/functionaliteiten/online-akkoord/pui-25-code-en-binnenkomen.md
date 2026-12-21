# PUI-25 Een code vragen en binnenkomen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ontvanger opent de link, vraagt een code van 6 cijfers per mail aan en komt daarmee binnen in een sessie voor alleen dat ene rapport; geen account of wachtwoord.
- **Stand in v1:** publiek op het adres van Mijn DZT; de codemail alleen met de flag `oplevering.akkoord.mail` (false). `[gecontroleerd]`.
- **Wie:** iedereen met een geldige link; vóór de identiteit, alleen POST met JSON, met een limiet per IP (`server.mjs:1374-1377`, `server.mjs:1390-1397`).
- **Schermen:** pagina `/oplevering-akkoord#<token>` (`server.mjs:1376`, `oplevering/akkoord.html`, `oplevering/akkoord.js:25-52`, `oplevering/akkoord.js:80-81`): Stuur mij een code, het codeveld, Verder en Nieuwe code.
- **Routes, functie of taak:** `POST /api/opleverakkoord/code` en `POST /api/opleverakkoord/in` (`server.mjs:1391`); `publiek.code` (`oplevering/akkoord.mjs:144-160`), `publiek.in` (`oplevering/akkoord.mjs:162-182`).
- **Regels:**
  - Een geldige link: het token heeft 43 tekens, de uitnodiging is niet verlopen of ingetrokken, hoort bij de afronding van nu zonder handtekening en er is nog geen akkoord (`oplevering/akkoord.mjs:88-93`, `oplevering/akkoord.mjs:28`).
  - Code vragen geeft altijd `{ ok: true }`, ook bij een onbekende link of te veel mails (`oplevering/akkoord.mjs:143`, `oplevering/akkoord.mjs:159`).
  - Hooguit 3 codemails per uur per uitnodiging; een nieuwe code maakt de vorige ongeldig; een code geldt 10 minuten en één keer (`oplevering/akkoord.mjs:25`, `oplevering/akkoord.mjs:150-154`).
  - Per code hooguit 5 pogingen; na 10 foute pogingen in 24 uur over alle codes van de uitnodiging gaat de coderoute dicht, ook voor een goede code (`oplevering/akkoord.mjs:102-104`, `oplevering/akkoord.mjs:170-175`, commentaar `oplevering/akkoord.mjs:9-11`).
  - De code wordt als sha256 van uitnodiging en code bewaard en tijdconstant vergeleken (`oplevering/akkoord.mjs:153`, `oplevering/akkoord.mjs:27`, `oplevering/akkoord.mjs:171`).
  - Met de goede code een sessie van 60 minuten, alleen als sha256 bewaard (`oplevering/akkoord.mjs:176-178`, `oplevering/akkoord.mjs:25`).
  - Per IP hooguit 20 verzoeken in tien minuten, anders 429 (`server.mjs:1266-1273`, `server.mjs:1395`).
  - De pagina bewaart niets in de browser; de sessie staat alleen in het geheugen (`oplevering/akkoord.js:1-2`).
- **Gegevens:** schrijft `oplevering_akkoordcode`, `oplevering_uitnodiging` (sessie); leest `oplevering`, `oplevering_mail`.
- **Toets:** `oplevering/toets.mjs:259`, `oplevering/toets.mjs:295`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `geldig`, `codesDicht`, `publiek.code`, `publiek.in` | `oplevering/akkoord.mjs:88`, `oplevering/akkoord.mjs:103`, `oplevering/akkoord.mjs:144`, `oplevering/akkoord.mjs:162` |
| de publieke routes, `binnenLimiet` | `server.mjs:1390`, `server.mjs:1266` |
| `stap1`, `stap2` | `oplevering/akkoord.js:25`, `oplevering/akkoord.js:35` |
