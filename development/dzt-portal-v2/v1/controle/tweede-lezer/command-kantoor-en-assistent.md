# Tweede lezer: command-kantoor-en-assistent

**Hoort bij:** [tweede-lezer.md](tweede-lezer.md). **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

**Steekproef:** 13 van de 2005 beweringen in dit domein, getrokken met `scripts/steekproef.py` (startwaarde 20261221).

**Oordeel:** `klopt`, `klopt deels` of `klopt niet`, met in de toelichting wat er in de code staat.

| # | Functionaliteit | Soort | Bewering | Oordeel | Toelichting |
|---|---|---|---|---|---|
| 1 | [KTM-29 Notities bij een meeting](../../modules/command-kantoor-en-assistent/kantoor-motor/functionaliteiten/chief/ktm-29-notities-bij-een-meeting.md) | Regels | hooguit `MAX_NOTITIE` = 20000 tekens, getoetst vóór de gewone lengte van 1000 (`kantoor/routes.mjs:260`, `kantoor/routes.mjs:599-602`) | klopt deels | `MAX_NOTITIE = 20000` staat op regel 260 en de toets vóór de lengtetoets op 599-603. De 1000 staat niet op de genoemde plekken: `MAX_VRAAG = 1000` staat in `kantoor/kern.mjs:228` en wordt getoetst op `kantoor/routes.mjs:604`. |
| 2 | [KTH-08 Bellen na vier werkdagen zonder antwoord](../../modules/command-kantoor-en-assistent/kantoor-hulp/functionaliteiten/offertedossier/kth-08-bellen-na-vier-werkdagen.md) | Routes, functie of taak | `dossierRonde`, stap 4 (`kantoor/dossier.mjs:96-103`). | klopt | Stap 4 van `dossierRonde` (bellen na `BELLEN_NA` werkdagen, één push) staat op regel 96-103. |
| 3 | [KTM-29 Notities bij een meeting](../../modules/command-kantoor-en-assistent/kantoor-motor/functionaliteiten/chief/ktm-29-notities-bij-een-meeting.md) | Regels | `NOTITIES` (`kantoor/werkwoord.mjs:217`) | klopt | `export const NOTITIES = /^\s*notities?\s*[:：]\s*(?=\S)/i` op regel 217. |
| 4 | [VND-57 Vrije momenten](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/agenda/vnd-57-vrije-momenten.md) | Routes, functie of taak | `vrijeMomenten` (`agenda.mjs:325`), `vrijeMomentenUit` (`agenda.mjs:303`), `bezet` (`agenda.mjs:289`) | klopt | `bezet` op 289, `vrijeMomentenUit` op 303 en `vrijeMomenten` op 325 in `agenda.mjs` in de hoofdmap. |
| 5 | [KTH-17 Melding offerteaanvraag met knop en voorgekozen klant](../../modules/command-kantoor-en-assistent/kantoor-hulp/functionaliteiten/prijsaanvraag/kth-17-melding-offerteaanvraag-met-knop.md) | Wie | het bericht en de knop zijn van de eigenaar (`kantoor/prijsaanvraag.mjs:156`). | klopt deels | Regel 156 geeft het bericht `van: 'secretaris'` en `aan: 'dennie'` met de knop in `actie`. Het bericht is dus aan de eigenaar gericht, niet van hem. Dat alleen de eigenaar de knop mag gebruiken, staat niet op deze regel. |
| 6 | [VND-16 Een todo afhandelen: Klaar, Niet nodig, terug en ongedaan](../../modules/command-kantoor-en-assistent/vandaag-en-dag/functionaliteiten/todo-en-takenlijst/vnd-16-een-todo-afhandelen.md) | Schermen | de Home van het portaal (`portaal/portaal.js:1129`) | klopt | Regel 1129 staat in `alGedaan` op de Home van het portaal en stuurt `POST /api/todo` met `actie: 'klaar'`. |
| 7 | [CMD-02 Het menu per rol](../../modules/command-kantoor-en-assistent/command/functionaliteiten/opbouw-en-navigatie/cmd-02-het-menu-per-rol.md) | Wie | per item een recht of een vlag van `/api/ik` (`app.js:240-260`) | klopt | De menu-items op 240-258 hebben elk een voorwaarde met `mag(...)` of een vlag als `st.ik.fit` of `st.ik.watchtower`. |
| 8 | [KTM-02 De bureaus van de medewerkers](../../modules/command-kantoor-en-assistent/kantoor-motor/functionaliteiten/scherm/ktm-02-de-bureaus-van-de-medewerkers.md) | Regels | Wat de eigenaar liet rusten op Open (`open_rust`) of als ticket stil zette (`linear_stil`) gaat niet op een bureau (`kantoor/bronnen.mjs:253-270`) | klopt deels | `leesRust`, `inRust` en `zonderRust` op 253-269 filteren vragen, ketens en Linear-tickets. De bewering laat de voorwaarden weg: rust geldt tot een datum en eindigt bij een nieuw bericht (261); een stil ticket alleen binnen `RUST_DAGEN` en niet als het urgent is of de deadline vandaag of voorbij is (266). |
| 9 | [ASS-38 Een gesprek vastleggen (leg_vast)](../../modules/command-kantoor-en-assistent/assistent-en-gesprek/functionaliteiten/gesprekstools/ass-38-een-gesprek-vastleggen.md) | Regels | onderwerp 1 tot 200 tekens, besluiten en vervolg hooguit 20 regels van 1 tot 500 tekens (`mcp-tools.mjs:428`). | klopt | `onderwerp: z.string().min(1).max(200)`, besluiten en vervolg `z.array(z.string().min(1).max(500)).max(20)` op regel 428. |
| 10 | [CMD-07 Hulp en uitleg](../../modules/command-kantoor-en-assistent/command/functionaliteiten/opbouw-en-navigatie/cmd-07-hulp-en-uitleg.md) | Schermen | het venster `hulpVenster` (`app.js:591-602`). | klopt | `function hulpVenster()` op 591-602. |
| 11 | [NOT-21 Een besluit op een dossierregel](../../modules/command-kantoor-en-assistent/notities/functionaliteiten/not-21-een-besluit-op-een-dossierregel.md) | Regels | Stap of mail: `besluit` is `ja`, `nee`, `later`, `klaar` of `voorstel`; zet `besloten_op` (`notities.mjs:234-236`) | klopt | Regel 235 toetst de vijf waarden; regel 236 zet `stand` en `besloten_op = now()`. Dit geldt voor soort `stap` of `mail` (234). |
| 12 | [ASS-46 Een beslisboom keuren](../../modules/command-kantoor-en-assistent/assistent-en-gesprek/functionaliteiten/vraag-dzt/ass-46-een-beslisboom-keuren.md) | Regels | geen dubbele knoop, geen knop zonder vraag, geen knop bij een advies (`vraagdzt/boom.mjs:26`, `vraagdzt/boom.mjs:30-31`) | klopt | Dubbele knoop op 26; knop zonder vraag op 30; knop bij een advies op 31. |
| 13 | [KTH-06 Opvolgvoorstel na twee werkdagen zonder antwoord](../../modules/command-kantoor-en-assistent/kantoor-hulp/functionaliteiten/offertedossier/kth-06-opvolgvoorstel-na-twee-werkdagen.md) | Stand in v1 | achter het beleid `opvolgconcept` in `mail_actie_beleid` (uit, schaduw of aan); beginwaarde `schaduw` (`migraties/510-offertedossier.sql:32`) | klopt | Regel 32 zet `opvolgconcept` op `schaduw`; de standen uit, schaduw en aan gebruikt `kantoor/dossier.mjs:82-88`. |

## Uitkomst

**Gelezen door:** tweede lezer (AI-agent, model Opus), 21 december 2026.

| Oordeel | Aantal |
|---|---|
| klopt | 10 |
| klopt deels | 3 |
| klopt niet | 0 |

De vindplaatsen kloppen allemaal. De drie afwijkingen zitten in de bewering zelf: een getal dat in een ander bestand staat, een voorwaarde die wegvalt en een woord ("van" in plaats van "aan") dat iets anders zegt dan de code.
