# WSC-07 Hulp en uitleg

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een vraagteken rechtsboven en Hulp en uitleg onderin het menu openen een blad met een korte uitleg van de schermen en een link naar de handleidingen in Learning.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** iedereen; de regels over Projecten, Tickets en Wie doet wat alleen met `werk.gebruiken` (`werk/scherm.js:4783-4786`).
- **Schermen:** het blad `#blad`; de knop `?` in de kop op de computer en in de navy kop op de telefoon voor het belletje van de inbox (`werk/scherm.js:4963-4966`); Hulp en uitleg in de lade en de zijbalk (`werk/scherm.js:4960`).
- **Routes, functie of taak:** geen route; `hulpBlad` (`werk/scherm.js:4775-4799`).
- **Regels:**
  - De uitleg noemt Mijn werk, de tegels en Volgende, Timer en Uren boeken, Projecten, Tickets, Wie doet wat, Klanten, Chat en Zoeken (`werk/scherm.js:4779-4790`). Na de overstap (`schrijver` is `portaal`) volgt een regel over Sluiten, Heropenen, Aanpassen, Leg vast, Klantcontact vastleggen en Opmerking, met + Ticket voor `werk.gebruiken`; daarvoor de regel dat status en toewijzing nog in Linear gaan (`werk/scherm.js:4791-4795`).
  - De link naar de handleidingen is `/learning#kennis` op het portaal en anders het adres van Learning (`werk/scherm.js:4774`, `werk/scherm.js:4796`).
  - De naam in de kop van het blad volgt de naam van de app (`werk/scherm.js:4777`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `hulpBlad`, `HANDLEIDING` | `werk/scherm.js:4775`, `werk/scherm.js:4774` |
| `vraagKnop` | `werk/scherm.js:4963` |
