# IDT-33 Ontgrendelen met een passkey

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ontgrendelt dit toestel op dit adres met een passkey.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina, de knop Ontgrendel met passkey (`eigenaarslot/slot.html:45`, `eigenaarslot/slot.js:49-58`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/ontgrendel/opties` (`eigenaarslot/slot.mjs:179-183`) en `POST /api/eigenaarslot/ontgrendel` met `id` en `response` (`eigenaarslot/slot.mjs:184-212`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Zonder passkey geven de opties 400 (`eigenaarslot/slot.mjs:181`). De opties bevatten een challenge, de `rpId`, `userVerification: required` en de id's van alle passkeys (`eigenaarslot/slot.mjs:182`). De challenge wordt een keer gebruikt en moet van de soort `in` zijn (`eigenaarslot/slot.mjs:63-71`, `eigenaarslot/slot.mjs:186`). De aanmelding wordt gekeurd met `controleerAanmelding` uit `klantportaal/webauthn.mjs` tegen de bewaarde sleutel, de teller en `webauthn_id` (`eigenaarslot/slot.mjs:192-195`). Bij een goede handtekening worden de teller en `laatst` bijgewerkt (`eigenaarslot/slot.mjs:196`). Een fout in de keuring telt als foute poging (`eigenaarslot/slot.mjs:199`, IDT-36). Bij succes komt er een rij in `eigenaar_ontgrendeling` met de SHA-256 van een nieuw cookie, de host en een vervaltijd van 12 uur (`SLOT_UUR`, `eigenaarslot/slot.mjs:29`, `eigenaarslot/slot.mjs:79-84`). Verlopen rijen worden daarbij verwijderd (`eigenaarslot/slot.mjs:81`). Het cookie heet `__Host-dzt_slot` op een adres onder het domein in `RP_ID` en anders `dzt_slot`, met `HttpOnly`, `SameSite=Lax` en `Path=/` (`eigenaarslot/slot.mjs:39-40`). Audit `eigenaarslot.ontgrendeld` met `via: passkey` (`eigenaarslot/slot.mjs:208`).
- **Gegevens:** schrijft `eigenaar_passkey` (`teller`, `laatst`), `eigenaar_slot` (`mislukt`, `slot_tot`), `eigenaar_ontgrendeling`, `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:154-162` (de passkey opent; een verkeerde handtekening niet), `eigenaarslot/toets.mjs:150` (na 12 uur weer dicht).
- **Zekerheid:** `[gecontroleerd]`. `controleerAanmelding` zelf is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST ontgrendel/opties'`, `'POST ontgrendel'` | `eigenaarslot/slot.mjs:179`, `eigenaarslot/slot.mjs:184` |
| `ontgrendelingMaken`, `SLOT_KOEK`, `koek` | `eigenaarslot/slot.mjs:79`, `eigenaarslot/slot.mjs:39-40` |
