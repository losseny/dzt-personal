# Chat en teambord: flags en instellingen

**Module:** [Chat en teambord](chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `scherm.delen` | Scherm delen in een gesprek met één collega: de knop en de routes `/api/chat/:id/scherm` | false | `migraties/1346-scherm-delen.sql:17-19`, `chat/routes.mjs:21`, `chat/routes.mjs:61`, `chat/routes.mjs:120` |
| `chat.koppeling` | Een groep koppelbaar maken en de leesroutes voor Claude | false | `migraties/1436-chat-koppelbaar.sql:11-13`, `chat/routes.mjs:15`, `chat/routes.mjs:69`, `chat/routes.mjs:78`, `chat/routes.mjs:216` |
| `teambord` | Het teambord voor de eigenaar en wie per persoon aan staat; ook Chat in het menu, de teller, het chat-icoon en de focus in de chat | false | `migraties/1380-teambord-modus.sql:17-18`, `teambord/routes.mjs:27`, `teambord/routes.mjs:39` |
| `teambord.team` | Het teambord voor het hele team (de kring) | false | `migraties/1380-teambord-modus.sql:19`, `teambord/routes.mjs:27`, `teambord/routes.mjs:40`, `teambord/routes.mjs:109` |
| `teambord.account:<id>` | Het teambord voor één account | bestaat niet tot de schakelaar hem zet | `teambord/schakelaar.mjs:13-14`, `teambord/routes.mjs:40`, `teambord/routes.mjs:110` |
| `todo.postgres` (`TODO_VLAG`) | Het aantal eigen to-do's in de Morning sync (vlag van de module van de to-do's) | niet nagezocht | `mail/todo-db.mjs:21`, `teambord/routes.mjs:191` |

De chat zelf heeft geen vlag: lijst, gesprek, bericht, gelezen, typen, reacties en draadjes staan altijd aan voor het team (`chat/routes.mjs:160-301`).

Vaste grenzen in de code:

| Grens | Waarde | Vindplaats |
|---|---|---|
| Collega's in een nieuw gesprek | 1 tot 20 | `chat/routes.mjs:173` |
| Naam van een groep | hooguit 80 tekens | `chat/routes.mjs:175`, `migraties/1081-chat.sql:7` |
| Tekst van een bericht | 1 tot 4000 tekens | `chat/routes.mjs:288`, `migraties/1081-chat.sql:22`, `werk/scherm.js:4534` |
| Gesprekken in de lijst | 100 | `chat/routes.mjs:165` |
| Berichten bij openen, verversen of in een draadje | 200 | `chat/routes.mjs:202`, `chat/routes.mjs:205` |
| `STAND_N`: berichten waarvan de stand meekomt bij verversen | 100 | `chat/routes.mjs:28` |
| `TYPT_MS`: hoe lang "typt" blijft staan | 6000 ms | `chat/routes.mjs:28` |
| Bewaartermijn van berichten | 1 jaar, opruimen hooguit eens per 3600e3 ms | `chat/routes.mjs:296-298` |
| `MIN_LEDEN` voor een koppelbare groep | 3 | `chat/routes.mjs:16` |
| `MAX_LEZEN` per aanroep van Claude; standaard | 200; 100 | `chat/routes.mjs:16`, `chat/routes.mjs:248` |
| Koppelbare groepen in de lijst | 50 | `chat/routes.mjs:237` |
| `OPEN_MIN`: scherm delen open zonder start | 10 minuten | `chat/routes.mjs:20` |
| `MAX_UUR`: scherm delen gestart | 2 uur | `chat/routes.mjs:20` |
| `MAX_SIGNALEN` per sessie; lengte van een signaal | 200; 1 tot 20000 tekens | `chat/routes.mjs:20`, `chat/routes.mjs:147` |
| `EMOJI` | zeven tekens, ook in een CHECK | `chat/routes.mjs:27`, `migraties/1439-chat-slack.sql:13` |
| `MODI` | `beschikbaar`, `focus`, `gesprek`, `onderweg`, `afwezig` | `teambord/routes.mjs:28` |
| `STANDAARD_MIN`; toegestaan | 90; 15 tot 600 minuten | `teambord/routes.mjs:29`, `teambord/routes.mjs:205` |
| `SYNC_MAX` per kaart | 5 | `teambord/routes.mjs:82` |
| Werktijd voor de plek | 08:00 tot 18:00, niet in het weekend of op een feestdag | `kantoorscherm/aanwezig.mjs:21`, `kantoorscherm/aanwezig.mjs:26-29` |
| Stille uren voor een push | voor 08:00 en vanaf 20:00 | `push.mjs:16`, `push.mjs:101` |
| `PORTAAL_URL` in de push | vast adres van het portaal | `teambord/routes.mjs:31` |
| `CHAT_MS`, `CHAT_BREED` | 3000 ms; 1000 px | `werk/scherm.js:4462` |
| Typen melden | hooguit eens per 3000 ms | `werk/scherm.js:4540` |
| Groeperen van berichten | binnen vijf minuten | `werk/scherm.js:4493` |
| Scherm delen in de browser | 15 beelden per seconde, geen geluid | `werk/scherm.js:4746` |

Op het toestel bewaart de module niets: in de gelezen delen van `werk/scherm.js`, `portaal/portaal.js` en `dzt-schil.js` staat geen `localStorage` of IndexedDB voor de chat of het teambord; `werk/offline.js:37-42` bewaart geen pad van deze module.
