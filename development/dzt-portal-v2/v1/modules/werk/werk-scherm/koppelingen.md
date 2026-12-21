# Werk-scherm: koppelingen

**Module:** [Werk-scherm](werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Andere modules

| Module | Wat | Vindplaats |
|---|---|---|
| service | De schermen Mijn werk, Tickets, Zoeken, het ticket, Dev, Wie doet wat, Cijfers en Beheer; de timerkaart (SVC-18); `volgendeDoel`; de flags `werk` en `werk.schrijver`; het manifest `werk/werk.webmanifest` staat in de indeling bij Service | `werk/scherm.js:281-685`, `werk/scherm.js:997-1398`, `werk/scherm.js:1456-1698`, `werk/scherm.js:3219-3411`, `werk/scherm.js:4858-4946` |
| projecten | Het bord, de projectpagina, Bespreken, de overdracht; `offlineKnop` staat op de projectpagina; `sleepbaar` en `meldOngedaan` worden er gebruikt; een projectnotitie en een meeting mogen offline wachten | `werk/scherm.js:1700-2296`, `werk/scherm.js:3412-3662`, `werk/scherm.js:3963-4452`, `werk/offline.js:32-33` |
| project-documenten | De documentatieschermen (WSC-29); een foto en een wijziging van een regel mogen offline wachten; `ontdoe` haalt geheimen eruit | `werk/scherm.js:2297-3218`, `werk/offline.js:30-31`, `werk/offline.js:44-52` |
| project-uitvoering | Voortgang en Scope en levering op de projectpagina (WSC-30) | `werk/scherm.js:3678-3800` |
| inkoop | Het vak Inkoop op de projectpagina (WSC-30) | `werk/scherm.js:3666-3676` |
| ritten-en-reiskosten | De tab Reiskosten van een project (RIT-29) | `werk/scherm.js:3793-3962` |
| declaraties | Kosten toevoegen op de tab Reiskosten (DEC-13) | `werk/scherm.js:3908-3932` |
| klanten | De lijst en de klantkaart (WSC-25), `GET /api/werkklanten`, `/api/werkklant/:id` | `werk/scherm.js:686-922` |
| kansen | De kansen op de klantkaart, `GET /api/kansen` | `werk/scherm.js:716-733` |
| gedeeld-uit-whatsapp | Het scherm Gedeeld (WSC-26) en Delen naar DZT (WSC-10), `/api/gedeeld` | `werk/scherm.js:923-996`, `werk/scherm.js:4970-4983` |
| chat-en-teambord | Chat (WSC-27) en scherm delen (WSC-28), `/api/chat` | `werk/scherm.js:4455-4771` |
| profiel-en-team | Seizoen (PRF-25), de moeilijkheid van een ticket (PRF-28), de profielfoto's `GET /api/profielen` | `werk/scherm.js:4801-4857`, `werk/scherm.js:5028` |
| beveiliging | De lijst Beveiliging (BEV-07), software per apparaat (BEV-10) | `werk/scherm.js:1399-1455` |
| uren | `GET /api/timer` bij elke beurt van de router; Stop en Weggooien op de timerkaart via `POST /api/timer` | `werk/scherm.js:5003`, `werk/scherm.js:290`, `werk/scherm.js:298` |
| identiteit | `GET /api/ik` met `permissies`, `rol`, `command`, `schrijver`, `portaal_offline`; de rol partner | `werk/scherm.js:5028-5035`, `server.mjs:1554-1558` |
| schil | `h`, `vul`, `toast`, `dztBevestig`, `dztDeel`, `dztAvatar` en `dztOffline` (`na`, `wachtrijen`, `opSlot`) uit `dzt-schil.js`; `dzt-app.css`; het portaalmenu kent `/werk` | `werk/scherm.js:11`, `werk/scherm.js:5041-5042`, `dzt-schil.js:410-414`, `dzt-schil.js:699` |
| home | Home registreert ook de werker van Service (CLAUDE.md, "Het portaal offline, fase 2") | `CLAUDE.md:2367-2368` `[alleen documentatie]` |
| zoeken-en-inbox | `inbox.js` zet het belletje in de kop; het staat in de cache van de werker | `werk/werk.html:424`, `werk/sw.js:12`, `werk/scherm.js:4962` |
| learning | De handleidingen onder `#kennis` | `werk/scherm.js:4774`, `werk/scherm.js:4082` |
| server | `STATISCH`, de hosts, `muteer` met `x-dzt-als` en `x-dzt-geschreven` | `server.mjs:1219-1223`, `server.mjs:1121-1145` |
| command | Naar Command | `werk/scherm.js:57-61` |

## Extern

| Wat | Heen en terug | Vindplaats |
|---|---|---|
| WebRTC tussen twee browsers | Het beeld van scherm delen, zonder STUN- of TURN-server; de signalen via de eigen server | `werk/scherm.js:4694-4695`, `werk/scherm.js:4749` |
| RustDesk | Een link `rustdesk://<ID>` opent de eigen RustDesk-client; de server en de sleutel staan in de code (waarde niet overgenomen) | `werk/scherm.js:2588-2593` |
| Google Sheets | Alleen via de route van Voortgang (de schil toont een link) | `werk/scherm.js:3715` |
| Het deelmenu van Android | `share_target` in het manifest | `werk/werk.webmanifest:16-20` |

## Claude (MCP)

Werk-scherm heeft geen eigen MCP-tools. De tools `werk_lezen`, `mijn_werk` en dergelijke gaan langs de routes van Service en Projecten, niet langs de schil `[onbekend]` (niet onderzocht in deze module).
