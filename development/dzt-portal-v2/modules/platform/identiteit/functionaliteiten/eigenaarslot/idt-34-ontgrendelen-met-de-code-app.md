# IDT-34 Ontgrendelen met de code-app

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ontgrendelt dit toestel op dit adres met een code van zes cijfers uit zijn code-app.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina, het veld Code uit je code-app (`eigenaarslot/slot.html:47`, `eigenaarslot/slot.js:65-72`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/ontgrendel` met `code` (`eigenaarslot/slot.mjs:184-212`, de tak in `eigenaarslot/slot.mjs:203-206`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Deze tak geldt als er geen `response` en geen `herstel` in de body staat en er een code-app is ingesteld (`eigenaarslot/slot.mjs:185`, `eigenaarslot/slot.mjs:200`, `eigenaarslot/slot.mjs:203`). De code wordt gekeurd met `keurTotp` met de laatst gebruikte tijdstap erbij; bij succes wordt de nieuwe tijdstap bewaard (`eigenaarslot/slot.mjs:204-205`). Volgens de toets werkt een code een keer (`eigenaarslot/toets.mjs:138`). De ontgrendeling, het cookie en de vervaltijd zijn zoals bij IDT-33. Audit `eigenaarslot.ontgrendeld` met `via: codeapp` of bij een fout `eigenaarslot.fout` (`eigenaarslot/slot.mjs:208`). De route valt onder de limiet per IP (`server.mjs:1524`). Het scherm maakt de velden leeg na een fout (`eigenaarslot/slot.js:71`).
- **Gegevens:** schrijft `eigenaar_slot` (`totp_stap`, `mislukt`, `slot_tot`), `eigenaar_ontgrendeling`, `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:138-149` (dan open op dit adres; de code werkt een keer; `app.` heeft zijn eigen ontgrendeling).
- **Zekerheid:** `[gecontroleerd]`. Hoe `keurTotp` de tijdstap gebruikt is niet gelezen (module klantportaal).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak code-app in `'POST ontgrendel'` | `eigenaarslot/slot.mjs:203` |
| Het formulier | `eigenaarslot/slot.js:65` |
