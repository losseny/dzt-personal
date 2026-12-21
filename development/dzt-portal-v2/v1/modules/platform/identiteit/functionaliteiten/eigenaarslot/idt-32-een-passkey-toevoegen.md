# IDT-32 Een passkey toevoegen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar voegt op een toestel een passkey toe, met een naam voor dat toestel.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina, het deel open, het formulier Passkey toevoegen op dit toestel; verborgen als `passkey_hier` onwaar is (`eigenaarslot/slot.html:80-83`, `eigenaarslot/slot.js:35`, `eigenaarslot/slot.js:91-102`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/passkey/opties` (`eigenaarslot/slot.mjs:150-162`) en `POST /api/eigenaarslot/passkey/nieuw` (`eigenaarslot/slot.mjs:163-178`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Inschrijven mag alleen ontgrendeld of als eerste factor (`eigenaarslot/slot.mjs:153`, `eigenaarslot/slot.mjs:170`). Hooguit tien passkeys (`MAX_PASSKEYS`, `eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:155`, `eigenaarslot/slot.mjs:171`). De opties bevatten een challenge die 5 minuten geldt en in het geheugen van het proces staat, met hooguit 50 tegelijk (`eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:55-62`). De `rp.id` is het domein in `RP_ID`, zodat een passkey op elk subadres werkt (`eigenaarslot/slot.mjs:12`, `eigenaarslot/slot.mjs:28`, `eigenaarslot/slot.mjs:158`). De algoritmen zijn -7, -257 en -8; `residentKey` en `userVerification` zijn verplicht; bestaande passkeys staan in `excludeCredentials` (`eigenaarslot/slot.mjs:159-160`). De gebruikersnaam in de opties is het e-mailadres van de eigenaar (`eigenaarslot/slot.mjs:158`). De registratie wordt gekeurd met `controleerRegistratie` uit `klantportaal/webauthn.mjs` tegen de challenge, de herkomst `https://` plus de host en de `rpId` (`eigenaarslot/slot.mjs:25`, `eigenaarslot/slot.mjs:45`, `eigenaarslot/slot.mjs:166`). De naam wordt ontdaan van stuurtekens en afgekapt op 60 tekens (`eigenaarslot/slot.mjs:167`). Een passkey die er al staat geeft 409 (`eigenaarslot/slot.mjs:172-173`). Bij de eerste factor komen er tien herstelcodes (`eigenaarslot/slot.mjs:174`). Het toestel is daarna ontgrendeld (`eigenaarslot/slot.mjs:176`). Audit `eigenaarslot.passkey_toegevoegd` (`eigenaarslot/slot.mjs:175`). De body mag hier 16384 bytes zijn (`server.mjs:1525`).
- **Gegevens:** schrijft `eigenaar_passkey`, `eigenaar_slot.webauthn_id`, `eigenaar_herstelcode`, `eigenaar_ontgrendeling`, `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:81-88` (een tweede factor zonder ontgrendeling niet, met wel; een echte passkey P-256).
- **Zekerheid:** `[gecontroleerd]`. `controleerRegistratie` zelf is niet gelezen (module klantportaal).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST passkey/opties'`, `'POST passkey/nieuw'` | `eigenaarslot/slot.mjs:150`, `eigenaarslot/slot.mjs:163` |
| `nieuweChallenge`, `neemChallenge` | `eigenaarslot/slot.mjs:56`, `eigenaarslot/slot.mjs:63` |
| Het formulier | `eigenaarslot/slot.js:91` |
