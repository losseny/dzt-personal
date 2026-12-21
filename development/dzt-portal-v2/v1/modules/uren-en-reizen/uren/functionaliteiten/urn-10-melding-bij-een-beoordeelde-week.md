# URN-10 Melding bij een beoordeelde week

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker krijgt een regel in het belletje als een ander zijn week goedkeurt of terugstuurt; de regel opent die week.
- **Stand in v1:** aan; een trigger in de database zonder flag (`migraties/1105-inbox-breed.sql:24-25`, `migraties/1201-uren-opmerking.sql:5-8`). `[gecontroleerd]` voor de trigger; of `inbox_meld` zelf achter een flag staat, is niet gelezen `[onbekend]`.
- **Wie:** de medewerker van de week.
- **Schermen:** het belletje (`inbox.js`, niet gelezen); de Uren-app opent `#week/<maandag>` (`urenapp/urenapp.js:1675-1681`).
- **Routes, functie of taak:** geen eigen route; een trigger op `uur_week`.
- **Regels:** de trigger loopt na een statuswijziging naar `goedgekeurd` of `teruggestuurd` (`migraties/1105-inbox-breed.sql:24-25`) en meldt alleen als de beoordelaar een ander is dan de medewerker (`migraties/1201-uren-opmerking.sql:6`). De tekst noemt het weeknummer en de status, met `, met een opmerking` als er bij goedkeuren een reden staat; de opmerking zelf staat er niet in (`migraties/1201-uren-opmerking.sql:7-8`).
- **Gegevens:** leest `uur_week`; schrijft via `inbox_meld` (tabel niet onderzocht).
- **Toets:** geen toets gevonden in de gelezen delen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de trigger; de werking van `inbox_meld` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `uur_week_inbox`, `naarWeek` | `migraties/1201-uren-opmerking.sql:5`, `urenapp/urenapp.js:1676` |
