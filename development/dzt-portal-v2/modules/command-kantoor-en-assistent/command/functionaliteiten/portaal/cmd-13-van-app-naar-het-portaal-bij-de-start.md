# CMD-13 Van app. naar het portaal bij de start

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie Command op `app.dztechnologies.dev` opent, gaat bij de start naar dezelfde plek op het portaal als dat mag: de eigenaar
  altijd (naar de portaalplek of naar `/command#…`), een ander alleen naar een plek die voor iedereen is.
- **Stand in v1:** aan. Alleen met verbinding en een lege wachtrij (`app.js:137-138`).
- **Wie:** de eigenaar (`cc.eigenaar` en het vaste e-mailadres, `app.js:132`; namen niet overgenomen); anderen zonder eigen
  Google-sessie (`app.js:134`).
- **Schermen:** geen; `location.replace` naar `https://portal.dztechnologies.dev…` (`app.js:141`).
- **Routes, functie of taak:** `doelOpPortaal` (`app.js:129-135`), `naarHetPortaal` (`app.js:136-143`), aangeroepen in de start na
  `GET /api/ik` (`app.js:6478`).
- **Regels:**
  - Alleen op de host `app.dztechnologies.dev` (`app.js:137`).
  - Staat er iets in de wachtrij van dit toestel, dan eerst versturen: het portaal ziet die wachtrij niet (`app.js:126-127`,
    `app.js:138`).
  - Een ander gaat niet naar `/sales`, `/salesapp`, `/command`, `/#concepten` of `/#notities` (`ALLEEN_EIGENAAR_OP_PORTAAL`,
    `app.js:128`, `app.js:134`).
  - Met een eigen Google-sessie op app. (geen Access) blijft een ander op app. (`app.js:133-134`).
  - app. uitzetten is volgens het commentaar het woord van de eigenaar (`app.js:123`).
- **Gegevens:** leest de wachtrij in IndexedDB (`app.js:138`).
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ALLEEN_EIGENAAR_OP_PORTAAL`, `doelOpPortaal`, `naarHetPortaal` | `app.js:128-143` |
| Aanroep in de start | `app.js:6478` |
