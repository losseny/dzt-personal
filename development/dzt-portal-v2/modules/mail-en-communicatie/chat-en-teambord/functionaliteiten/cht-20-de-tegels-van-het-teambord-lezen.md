# CHT-20 De tegels van het teambord lezen

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per collega op het bord een tegel met plek, modus en "bezig met", plus het aantal ongelezen berichten in je gesprek met hem; daarbij je eigen modus en de uitleg.
- **Stand in v1:** achter de flag `teambord` (false), via `bordAan` (CHT-19).
- **Wie:** wie het bord heeft, niet de agent (`teambord/routes.mjs:160`).
- **Schermen:** de tegels onder de profielen op `portaal#team` (`bordStand`, `portaal/portaal.js:1377-1389`; CHT-26).
- **Routes, functie of taak:** `GET /api/teambord` (`teambord/routes.mjs:159-176`); `tegelVan` (`teambord/routes.mjs:52-72`); `focusUitAgenda` (`teambord/routes.mjs:43-50`); `mijnModus` (`teambord/routes.mjs:151-154`).
- **Regels:**
  - Het team en hun agenda van vandaag komen uit `leesTeamVandaag` (`teambord/routes.mjs:162`, `kantoorscherm/routes.mjs:87-90`); op het bord alleen wie `opBord` toelaat (`teambord/routes.mjs:163`).
  - Plek: buiten werktijd geen plek; anders de gemeten stand (zelf gezet of het wifi-seintje), anders `standVan` uit de agenda (`teambord/routes.mjs:57-58`). Buiten werktijd is weekend, feestdag, voor 08:00 of vanaf 18:00 (`kantoorscherm/aanwezig.mjs:21`, `kantoorscherm/aanwezig.mjs:26-29`). Zonder agenda op een werkdag is de stand kantoor (`kantoorscherm/aanwezig.mjs:46-48`).
  - Modus, in deze volgorde: een eigen lopende rij in `teambord_modus`; een lopend focusblok uit Google (`eventType` `focusTime`, niet geannuleerd, niet zelf afgewezen); Afwezig als de plek vrij is; buiten werktijd niets; anders Beschikbaar (`teambord/routes.mjs:46-48`, `teambord/routes.mjs:60-63`).
  - Bezig met: het project van de lopende `timer`; een stagiair die kijkt ziet alleen dat de collega werkt; zonder timer "in een afspraak tot HH:MM" bij een lopende zakelijke afspraak, zonder titel of plek (`teambord/routes.mjs:64-70`, `teambord/routes.mjs:166`, `teambord/routes.mjs:173`). Nooit to-do's (`teambord/routes.mjs:10`).
  - Ongelezen per collega: berichten boven `gelezen_tot` in het gesprek zonder naam met precies jullie twee (`teambord/routes.mjs:167-170`, `teambord/routes.mjs:175`).
  - `uitleg` is de vaste tekst `UITLEG` (`teambord/routes.mjs:30`, `teambord/routes.mjs:174`).
  - Alleen lezen; niets in het log (`teambord/routes.mjs:15`).
- **Gegevens:** leest `teambord_modus`, `timer`, `project`, `chat_lid`, `chat_gesprek`, `chat_bericht`, `feature_flag`; de agenda en de plek via `kantoorscherm/` (bronnen daar niet gelezen).
- **Toets:** `teambord/toets.mjs:17-38` (de tegel, puur), `teambord/toets.mjs:112` (ongelezen op de tegel).
- **Zekerheid:** `[gecontroleerd]` voor `teambord/routes.mjs`; wat `leesTeamVandaag` en `standVan` precies doen, is `[onbekend]` (module `profiel-en-team`).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/teambord'`, `tegelVan`, `focusUitAgenda` | `teambord/routes.mjs:159`, `teambord/routes.mjs:56`, `teambord/routes.mjs:44` |
| `bordStand` | `portaal/portaal.js:1377` |
