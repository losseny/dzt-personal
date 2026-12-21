# NOT-05 Een notitie wijzigen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker wijzigt titel, tekst, project, klant of privé. Hij stuurt de versie mee waarop hij werkte; heeft een ander intussen gewijzigd, dan krijgt hij 409. De vorige stand blijft als versie bewaard.
- **Stand in v1:** aan; geen vlag (`notities.mjs:284-302`).
- **Wie:** `notitie.schrijven` en de notitie moet zichtbaar zijn (`notities.mjs:285-286`, `notities.mjs:75-79`). Alleen de maker zet een notitie privé of gedeeld (`notities.mjs:290`).
- **Schermen:** Command en portaal bewaren vanzelf (zie [NOT-06](not-06-vanzelf-bewaren-herstelkopie-en-conflict.md)); het venster op de klantkaart met Opslaan (`app.js:512`).
- **Routes, functie of taak:** `PUT /api/notities/:id` (`notities.mjs:284-302`); de functie `bewaar` schrijft de vorige stand naar `notitie_versie` en verhoogt `row_version` (`notities.mjs:81-86`).
- **Regels:** `row_version` is verplicht; een andere waarde dan in de database geeft 409 (`notities.mjs:287-288`). De rij wordt vergrendeld met `FOR UPDATE` (`notities.mjs:76`). Een notitie met `meeting_dag` kan niet privé worden (`notities.mjs:291`). Een andere `klant_id` wordt los van de versies gezet en zet `vragen_op` (`notities.mjs:297`). Verandert er niets aan titel, tekst, project of privé, dan komt er geen versie en geen audit (`notities.mjs:298`). Audit `notitie.gewijzigd` (`notities.mjs:300`).
- **Gegevens:** leest en schrijft `notitie`; schrijft `notitie_versie`; `audit_event`.
- **Toets:** `toets.mjs:2290`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/notities/:id'`, `pak`, `bewaar` | `notities.mjs:284`, `notities.mjs:75`, `notities.mjs:81` |
