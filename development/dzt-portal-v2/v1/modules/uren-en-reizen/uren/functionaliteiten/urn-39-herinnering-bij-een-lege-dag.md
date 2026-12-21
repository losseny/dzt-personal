# URN-39 Herinnering bij een lege dag

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een werkdag krijgt wie dat zelf aanzette één pushmelding met een vaste tekst als zijn dag nog geen uren heeft.
- **Stand in v1:** schaduw: achter de flag `uren.herinnering`, beginwaarde false, met `uren.herinnering.schaduw`, beginwaarde true (`migraties/998-uren-herinnering.sql:21-22`). Met die beginwaarden is de stand `schaduw` (`urenapp/herinnering.mjs:20`): de ronde legt alleen vast wie een herinnering zou krijgen en verstuurt niets (`urenapp/herinnering.mjs:48-50`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** actieve gebruikers met een toestel waarop `uren` aan staat (`urenapp/herinnering.mjs:40-43`).
- **Schermen:** geen scherm; de melding opent de Uren-app (`urenapp/sw.js:67-89`).
- **Routes, functie of taak:** geen route; de taak `uren-herinnering` (`server.mjs:2114-2119`); functie `urenHerinnerRonde` (`urenapp/herinnering.mjs:34-72`).
- **Regels:** stand `aan` als `uren.herinnering` aan staat, `schaduw` als alleen `uren.herinnering.schaduw` aan staat, anders `uit` (`urenapp/herinnering.mjs:20`, `urenapp/herinnering.mjs:36`). Alleen op maandag tot en met vrijdag, geen feestdag, tussen 17:00 en 20:00 Nederlandse tijd (`urenapp/herinnering.mjs:17`, `urenapp/herinnering.mjs:23`, `urenapp/herinnering.mjs:39`). Niet als de dag uren heeft of een goedgekeurde hele vakantiedag is (`urenapp/herinnering.mjs:25-26`). Niet als de eigen agenda van die dag een afwezigheid toont; een fout bij het lezen telt als niet afwezig (`urenapp/herinnering.mjs:47`, `urenapp/herinnering.mjs:75`, `server.mjs:2115`). Hooguit één per persoon per dag: de rij in `uren_herinnering_dag` komt er voor het versturen (`urenapp/herinnering.mjs:48-49`). In de schaduw wordt alleen vastgelegd (`urenapp/herinnering.mjs:50`). Vlak voor versturen wordt opnieuw gekeken of de dag leeg is en de stand `aan`; zo niet, dan gaat de rij weg (`urenapp/herinnering.mjs:55-58`). De tekst is `DZT Uren` met `Je uren van vandaag staan nog leeg.` (`urenapp/herinnering.mjs:17`, `urenapp/herinnering.mjs:61`). Een verlopen toestel wordt gemarkeerd (`urenapp/herinnering.mjs:63`).
- **Gegevens:** schrijft `uren_herinnering_dag`, `push_toestel`; leest `uur`, `verlof`, `push_toestel`, `app_users`, `gebruiker`, `feature_flag`.
- **Toets:** `urenapp/toets.mjs:369`.
- **Zekerheid:** `[gecontroleerd]`; `stuurPush` en `feestdag` zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `urenHerinnerRonde`, `herinnerStand`, `isWerkdag`, `afwezigInAgenda`, de taak `uren-herinnering` | `urenapp/herinnering.mjs:34`, `urenapp/herinnering.mjs:20`, `urenapp/herinnering.mjs:23`, `urenapp/herinnering.mjs:75`, `server.mjs:2114` |
