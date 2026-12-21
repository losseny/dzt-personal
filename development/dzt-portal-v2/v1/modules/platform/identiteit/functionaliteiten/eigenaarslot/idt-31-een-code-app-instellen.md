# IDT-31 Een code-app instellen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar koppelt een code-app: de server maakt een geheim met een QR-code, de eigenaar bevestigt met een code van zes cijfers. Daarna is het toestel ontgrendeld en bij de eerste factor verschijnen tien herstelcodes.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina, de delen Eerst inschrijven en bevestigen (`eigenaarslot/slot.html:54-66`, `eigenaarslot/slot.js:73-90`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/codeapp/start` (`eigenaarslot/slot.mjs:125-135`) en `POST /api/eigenaarslot/codeapp/bevestig` (`eigenaarslot/slot.mjs:136-149`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Inschrijven mag alleen als het toestel ontgrendeld is of als er nog geen factor is (`magInschrijven`, `eigenaarslot/slot.mjs:98-102`). Staat er al een code-app, dan 409 (`eigenaarslot/slot.mjs:129`). Het nieuwe geheim wordt versleuteld met de kluis in `totp_nieuw` gezet (`eigenaarslot/slot.mjs:46`, `eigenaarslot/slot.mjs:131`). De start geeft het geheim, de `otpauth`-URI en de QR-code als SVG terug (`eigenaarslot/slot.mjs:132-133`). In de URI staat het e-mailadres van de eigenaar als naam (`eigenaarslot/slot.mjs:132`). Bevestigen keurt de code met `keurTotp` uit `klantportaal/login.mjs` (`eigenaarslot/slot.mjs:24`, `eigenaarslot/slot.mjs:142`); een foute code geeft 400 en stelt niets in (`eigenaarslot/slot.mjs:143`). Bij een goede code wordt `totp_nieuw` het geheim en wordt de tijdstap bewaard (`eigenaarslot/slot.mjs:144`). Zijn er nog geen herstelcodes, dan worden er tien gemaakt en eenmalig teruggegeven (`eigenaarslot/slot.mjs:145`, `eigenaarslot/slot.mjs:34`). Het toestel is daarna ontgrendeld (`eigenaarslot/slot.mjs:147`). Audit `eigenaarslot.codeapp` zonder details (`eigenaarslot/slot.mjs:146`). Bevestigen valt onder de limiet per IP (`server.mjs:1524`). Het scherm wist het geheim en de QR-code na bevestigen (`eigenaarslot/slot.js:87`).
- **Gegevens:** schrijft `eigenaar_slot` (`totp_nieuw`, `totp_geheim`, `totp_stap`), `eigenaar_herstelcode`, `eigenaar_ontgrendeling`, `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:64-79` (een foute code stelt niets in, tien herstelcodes, meteen ontgrendeld, het geheim alleen versleuteld).
- **Zekerheid:** `[gecontroleerd]`. `keurTotp` en `nieuwGeheim` zelf zijn niet gelezen (module klantportaal).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST codeapp/start'`, `'POST codeapp/bevestig'` | `eigenaarslot/slot.mjs:125`, `eigenaarslot/slot.mjs:136` |
| `magInschrijven` | `eigenaarslot/slot.mjs:98` |
| `dicht`, `open` (de kluis) | `eigenaarslot/slot.mjs:46-47` |
| De kluis in de server | `server.mjs:479` |
