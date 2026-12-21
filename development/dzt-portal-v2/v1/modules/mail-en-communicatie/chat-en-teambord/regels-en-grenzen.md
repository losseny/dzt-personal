# Chat en teambord: regels en grenzen

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de module altijd afdwingt of nooit doet, los van één functionaliteit.

1. **Alleen leden lezen een gesprek, ook de eigenaar.** Elke route met een gesprek-id gaat door `lid`; wie geen lid is, krijgt 404 (`chat/routes.mjs:40-44`, `migraties/1081-chat.sql:2`). De enige uitzondering is de leesroute voor Claude; daar moet de eigenaar ook lid zijn (`chat/routes.mjs:236`, `chat/routes.mjs:245`).
2. **Alleen het team.** Actief, een DZT-adres en niet de rollen `agent`, `partner`, `marketing`, `klant` of `kantoorscherm` (`chat/routes.mjs:23`). Het teambord gebruikt een andere kring: daar valt ook `finance` buiten (`hulp.mjs:13`).
3. **Geen AI.** Er gaat geen bericht naar een model (`chat/routes.mjs:4`, `migraties/1081-chat.sql:4`); het teambord stuurt niets naar een model (`teambord/routes.mjs:3`). De leesroute voor Claude geeft berichten aan de lokale MCP van de eigenaar, door het privacyfilter (`chat/routes.mjs:252`).
4. **Geen tekst buiten het gesprek.** De inbox krijgt wie schreef en nooit de tekst (`migraties/1081-chat.sql:4`, `migraties/1207-chat-noemen.sql:12-16`); de pushes van Dringend en de ronde hebben een vaste tekst met een voornaam of een aantal (`teambord/routes.mjs:143`, `teambord/routes.mjs:232`).
5. **De agent nergens.** 404 in elke route van de chat en het teambord (`chat/routes.mjs:36`, `chat/routes.mjs:41`, `chat/routes.mjs:77`, `teambord/routes.mjs:160`, `teambord/routes.mjs:179`, `teambord/routes.mjs:201`) en `chatkoppeling` in `AGENT_NOOIT` (`server.mjs:392`).
6. **Fouten zeggen niets.** Wie niet mag, krijgt 404 `onbekend`, niet 403 (`chat/routes.mjs:37`, `chat/routes.mjs:43`, `teambord/routes.mjs:160`). Uitzondering: de rolregels van de signalen geven 403 (`chat/routes.mjs:149-150`).
7. **Audit alleen ids en aantallen.** De module schrijft deze audit-acties: `chat.gesprek` (aantal leden, `chat/routes.mjs:187`), `chat.koppelbaar` (`aan`, `chat/routes.mjs:227`), `chat.koppeling.lezen` (aantal, `chat/routes.mjs:253`), `scherm.start` (gesprek, `chat/routes.mjs:129`), `scherm.stop` (`chat/routes.mjs:140`), `scherm.kijk` (`chat/routes.mjs:156`). Geen audit voor een bericht, gelezen, een reactie, typen, Dringend of de modus. Het teambord schrijft geen audit.
8. **Eén gesprek per paar.** Een gesprek zonder naam met dezelfde twee leden wordt nooit twee keer gemaakt: een advisory lock op het paar (`chat/routes.mjs:179-183`).
9. **Ledenlijst ligt vast.** Een gesprek krijgt na het maken geen nieuwe leden en er is geen route om leden te verwijderen of een gesprek te wissen (`chat/routes.mjs:5`, `chat/routes.mjs:103-302`).
10. **Een jaar bewaren**, bij het schrijven en hooguit eens per uur per proces (`chat/routes.mjs:294-299`).
11. **Toestand in het geheugen van één proces.** "Is aan het typen", de signalen van scherm delen en het moment van opruimen staan niet in de database (`chat/routes.mjs:30-31`, `chat/routes.mjs:49`, `chat/routes.mjs:98`).
12. **Geen geschiedenis van de modus.** Eén rij per persoon, overschreven en daarna gewist (`migraties/1380-teambord-modus.sql:3`, `teambord/routes.mjs:206-208`, `teambord/routes.mjs:221`).
13. **Eén Dringend per afzender per focusblok**, in de database vastgelegd in `teambord_modus.dringend` (`teambord/routes.mjs:133-135`).
14. **Stille uren** voor beide pushes: voor 08:00 en vanaf 20:00 geen push (`push.mjs:16`, `push.mjs:101`, `teambord/routes.mjs:138`, `teambord/routes.mjs:228`).
15. **Stagiair kijkt beperkt** op het teambord: geen project, klant of titel van een ander (`teambord/routes.mjs:65`, `teambord/routes.mjs:86-95`).
16. **Privé blijft buiten de Morning sync:** to-do's met domein Private of gevoelig tellen niet mee en alleen het aantal (`teambord/routes.mjs:190-194`).
