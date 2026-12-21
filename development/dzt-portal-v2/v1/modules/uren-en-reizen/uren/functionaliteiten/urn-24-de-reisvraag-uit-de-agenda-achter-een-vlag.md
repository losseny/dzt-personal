# URN-24 De reisvraag uit de agenda (achter een vlag)

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vlucht heen en een vlucht terug met een klantafspraak ertussen worden één vraag; Ja schrijft per dag een regel op het klantproject.
- **Stand in v1:** achter de flag `uren.reisvraag`, beginwaarde false (`migraties/1155-uren-reisvraag.sql:5-6`, `uren.mjs:413`, `uren.mjs:423`). De schermen die de vraag stellen zijn bovendien doorgestuurd: Command `#uren` opent `/urenapp` en `open` opent `/` (`app.js:117`, `app.js:121`, `app.js:389-390`, `app.js:129-143`); de Uren-app vraagt hem niet (`uren.mjs:961`). `[gecontroleerd]`; de stand van de flag in productie is `[onbekend]`.
- **Wie:** `uur.eigen`; alleen als de vlag `uren.reisvraag` aan staat.
- **Schermen:** Command: de strook en `reisVenster` (`app.js:1029`, `app.js:1104-1125`) en Open (`app.js:7749`); de Uren-app vraagt hem niet (`uren.mjs:961`).
- **Routes, functie of taak:** `GET /api/urenvoorstel` met `vragen` of `reizen` (`uren.mjs:962-963`); `POST /api/urenvoorstel` met `ja` (`uren.mjs:971-987`); functie `reisHerkennen` (`uren.mjs:467-521`).
- **Regels:** met de vlag uit draait de herkenning niet (`uren.mjs:413`, `uren.mjs:423`). Met de vlag aan leest de agenda 14 dagen ruimer (`uren.mjs:413-414`, `uren.mjs:434`). Vluchten worden per twee gepaard; bij minder dan twee of een oneven aantal komt er niets (`uren.mjs:477`, `uren.mjs:485-486`); een paar met meer dan 14 dagen ertussen telt niet (`uren.mjs:461`, `uren.mjs:487`); zonder klantafspraak ertussen of zonder taak `travel hours` op dat project komt er geen vraag (`uren.mjs:488-496`). De vraag is nooit zeker en staat van de terugkomdag tot zeven dagen daarna (`uren.mjs:431`, `uren.mjs:434`, `uren.mjs:597-598`); geen vraag als hij zelf al een uur op dat project in die dagen schreef (`uren.mjs:592-594`). Ja rekent de reis opnieuw uit, legt het antwoord `auto` vast (een tweede Ja geeft 409) en schrijft de dagen met bron `assistent` (`uren.mjs:973-986`).
- **Gegevens:** schrijft `uur`, `uur_assistent`; leest `project`, `klant`, `project_taak`, `taak`.
- **Toets:** `toets.mjs:1295-1396` met de agenda uit `toets-uren-reis-agenda.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor de code; of de vlag in productie aan staat is `[onbekend]`. De beginwaarde is uit (`migraties/1155-uren-reisvraag.sql:5-6`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `reisHerkennen`, de tak `ja`, `reisVenster` | `uren.mjs:467`, `uren.mjs:971`, `app.js:1104` |
