# CAR-32 Vanzelf versturen bij goedkeuren

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met een eigen schakelaar gaat de klaar-mail meteen bij goedkeuren weg, zonder de knop Verstuur. Goedkeuren blijft de klik van de eigenaar.
- **Stand in v1:** achter de flag `care.mail.auto`, beginwaarde false; werkt alleen samen met `care.mail` (`migraties/1311-care-mail-auto.sql:3-5`, `care/rapport.mjs:621`). `[gecontroleerd]`.
- **Wie:** de eigenaar, bij goedkeuren (CAR-26).
- **Schermen:** de vraag bij Goedkeuren noemt het (`care/rapport-scherm.js:155`).
- **Routes, functie of taak:** deel van `POST /api/carerapporten/:id/goedkeuren` (`care/rapport.mjs:618-623`).
- **Regels:** alleen met een contactadres, beide flags aan en als de laatste mail voor dit rapport niet `bezig`, `geaccepteerd` of `onbekend` is; dat wordt vooraf gekeken zodat een botsing op de unieke index het goedkeuren niet terugdraait (`care/rapport.mjs:618-621`). Daarna `careMail` zoals bij CAR-31 (`care/rapport.mjs:622`). Het antwoord krijgt `verstuurd: 'ja'` (`care/rapport.mjs:623`).
- **Gegevens:** zie CAR-31.
- **Toets:** `care/toets-rapport.mjs:243`, `care/toets-rapport.mjs:252`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `AUTO_VLAG`, het blok in goedkeuren | `care/rapport.mjs:32`, `care/rapport.mjs:618` |
