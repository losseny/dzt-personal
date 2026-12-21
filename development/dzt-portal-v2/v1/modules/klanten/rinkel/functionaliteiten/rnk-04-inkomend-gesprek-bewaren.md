# RNK-04 Een inkomend gesprek van een klant bewaren

**Module:** [Rinkel](../rinkel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** is de beller herkend (RNK-03), dan bewaart het portaal het id van het gesprek van Rinkel met de klant en de naam van de
  contactpersoon, zodat het opnemen (RNK-06) erbij kan. Het nummer van de beller wordt niet bewaard.
- **Stand in v1:** aan; geen flag (`rinkel/routes.mjs:41-47`).
- **Wie:** geen gebruiker (onderdeel van RNK-01).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/rinkel/<sleutel>` met `{ id, datetime, to, from }` (`rinkel/routes.mjs:3`); `ontvang` (`rinkel/routes.mjs:46-47`).
- **Regels:**
  - Eén rij per id van Rinkel; dezelfde gebeurtenis nog een keer doet niets (`ON CONFLICT (id) DO NOTHING`, `rinkel/routes.mjs:46`).
  - De naam van de contactpersoon wordt op 200 tekens afgekapt (`rinkel/routes.mjs:46`, `migraties/1082-rinkel.sql:14`).
  - Kolommen zijn `id`, `klant_id`, `contact`, `gemaakt`; geen kolom voor een nummer (`migraties/1082-rinkel.sql:11-15`).
  - Wordt een klant verwijderd, dan gaan zijn gesprekken mee (`ON DELETE CASCADE`, `migraties/1082-rinkel.sql:13`).
  - `datetime` en `to` worden niet gelezen (`rinkel/routes.mjs:29-48`).
  - Uitkomst `klant` (`rinkel/routes.mjs:47`).
- **Gegevens:** schrijft `rinkel_gesprek`.
- **Toets:** `rinkel/toets.mjs:51`; geen nummer in de database `rinkel/toets.mjs:64`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het bewaren | `rinkel/routes.mjs:46` |
| `rinkel_gesprek` | `migraties/1082-rinkel.sql:11` |
