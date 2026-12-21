# Achtergrond en AI: koppelingen met andere modules

**Module:** [Achtergrond en AI](../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De namen van de modules komen uit [aanpak/indeling.md](../../../../aanpak/indeling.md). Van de andere modules zijn alleen de regels met de import of de aanroep gelezen.

## Wat andere modules van deze module gebruiken

| Module (map of bestand in de repo) | Wat het gebruikt | Vindplaats |
|---|---|---|
| server (`server.mjs`) | Het register maken, alle taken aanmelden, `ruimOp`, `wegingStand`, `legVast`, `wek`, `laadFilter`, `laadRoute`, `routeStand`, `pushRonde`, `stuurPush`, `stilUur`; de route `GET /api/achtergrond` | `server.mjs:21-24`, `server.mjs:69`, `server.mjs:686`, `server.mjs:1742-1750` |
| command (`app.js`) | Het scherm AI en automatisering (ACH-13) | `app.js:3193` |
| command (`sw.js`) | Toont een pushbericht en opent de link of de knop | `sw.js:88-99`, `sw.js:107` |
| home (`portaal/portaal.js`) | Een kaart met een link naar het scherm | `portaal/portaal.js:1941` |
| regels-en-ketens (`regels/`) | De triggers `achtergrond_rood` en `model_faalt` lezen `achtergrond.lijst()` (velden `oordeel`, `waarom`, `modelfout`, `reeks`, `reeks_sinds`, `soort`); de trigger `push_verlopen` leest `push_toestel` | `server.mjs:2287`, `regels/kern.mjs:30-52`, `regels/kern.mjs:53-55`, `regels/routes.mjs:22` |
| mail-weging-en-concepten (`mail/weging.mjs`) | De startfunctie `vraagClaudeCli`: `filterStap`, `metRoute`, `modelVoor`, `foutSoort`, `telModel` | `mail/weging.mjs:22-24`, `mail/weging.mjs:89-107` |
| mail (`mail/stil.mjs`) | `stuurPush`, `werkStil`, `commandLink`, `DAG_MAX`; schrijft zelf `push_bericht` met de soort `stil` | `mail/stil.mjs:20`, `mail/stil.mjs:173-194` |
| mail-kern (`mail/routes.mjs`) | `keurInschrijving` in de routes `GET /push`, `POST /push` en `DELETE /push/:id` die `push_toestel` lezen, schrijven en wissen; `legVast` voor `mail-concept-opdracht` | `mail/routes.mjs:25`, `mail/routes.mjs:29-30`, `mail/routes.mjs:35`, `mail/routes.mjs:636-650` |
| mail-naar-werk (`mail/notion-todo.mjs`) | `commandLink` | `mail/notion-todo.mjs:25`, `mail/notion-todo.mjs:46` |
| kantoor-motor (`kantoor/motor.mjs`) | De startfuncties `vraagClaudeStroom` en `vraagClaudeOnderzoek`: `filterStap`, `metRoute`, `modelVoor`, `foutSoort`, `telModel`, `tokensVan`; `elke` voor de lus van het Kantoor; `stuurPush`, `werkStil`, `commandLink`, `STIL_VOOR` | `kantoor/motor.mjs:23-25`, `kantoor/motor.mjs:39`, `kantoor/motor.mjs:82-89`, `kantoor/motor.mjs:160-161`, `kantoor/motor.mjs:1207` |
| kantoor-hulp (`kantoor/feedback.mjs`, `kantoor/dossier.mjs`) | `legVast` voor `feedback-indeling`; `werkStil` | `kantoor/feedback.mjs:18`, `kantoor/feedback.mjs:98`, `kantoor/dossier.mjs:21`, `kantoor/dossier.mjs:50` |
| learning (`learning/`) | De startfunctie `vraagMetBeelden`: `filterStap`, `metRoute`, `modelVoor`, `foutSoort`, `telModel`; `stuurPush`; `keurInschrijving` | `learning/kennis-aanpassen.mjs:20-22`, `learning/kennis-aanpassen.mjs:104-123`, `learning/push.mjs:12`, `learning/routes.mjs:25`, `learning/routes.mjs:389` |
| vandaag-en-dag (`dag/lijst.mjs`, `meldingen/bundel.mjs`) | De startfunctie `vraagBeeld`: `metRoute`, `modelVoor`, `foutSoort`, `telModel` (zonder `filterStap`); `stuurPush`, `werkStil`, `commandLink` | `dag/lijst.mjs:16-17`, `dag/lijst.mjs:115-118`, `meldingen/bundel.mjs:24` |
| chat-en-teambord (`chat/routes.mjs`, `teambord/routes.mjs`) | `filterStap` en `filterStand` bij het lezen van een gesprek voor een koppeling: de berichten gaan door het filter en het antwoord noemt de stand; `stilUur`, `stuurPush` | `chat/routes.mjs:9`, `chat/routes.mjs:252-254`, `teambord/routes.mjs:21` |
| service (`werk/troubleshoot.mjs`, `werk/escalatie.mjs`, `werk/push.mjs`) | `bouwFilter` en `zetTerug` rechtstreeks, los van de stand van ACH-25; `stilUur`, `stuurPush` | `werk/troubleshoot.mjs:23`, `werk/troubleshoot.mjs:193-195`, `werk/troubleshoot.mjs:273`, `werk/escalatie.mjs:23`, `werk/push.mjs:13` |
| projecten (`werk/projectnotitie.mjs`, `werk/projecten.mjs`) | `wekNa`; `stilUur`, `stuurPush` | `werk/projectnotitie.mjs:6`, `werk/projectnotitie.mjs:145`, `werk/projecten.mjs:25` |
| assistent-en-gesprek (`vraagdzt/vraag.mjs`) | `bouwFilter` en `zetTerug` rechtstreeks | `vraagdzt/vraag.mjs:18`, `vraagdzt/vraag.mjs:140-146` |
| gedeeld-uit-whatsapp (`deel/routes.mjs`) | `wek`, `wekNa` | `deel/routes.mjs:15`, `deel/routes.mjs:50`, `deel/routes.mjs:104` |
| notities (`notitie-dossier.mjs`) | `stuurPush`, `werkStil`, `commandLink` | `notitie-dossier.mjs:34`, `notitie-dossier.mjs:240-245` |
| werknemers-en-locatie (`locatie/herinnering.mjs`) | `stuurPush`, `werkStil`, `commandLink` | `locatie/herinnering.mjs:15` |
| profiel-en-team (`seizoen/push.mjs`) | `stuurPush` | `seizoen/push.mjs:10` |
| uren (`urenapp/herinnering.mjs`, `urenapp/routes.mjs`) | `stuurPush`; `keurInschrijving` | `urenapp/herinnering.mjs:13`, `urenapp/routes.mjs:18`, `urenapp/routes.mjs:449` |
| declaraties (`declaraties/bundel.mjs`) | `werkStil` | `declaraties/bundel.mjs:21`, `declaraties/bundel.mjs:129` |
| prive (`groei/rapport.mjs`, `fit/coach.mjs`) | `stuurPush`, `stilUur`, `commandLink` | `groei/rapport.mjs:14`, `fit/coach.mjs:15` |
| project-uitvoering (`ontvangst/`) | `stuurPush` en `stilUur` krijgt de ronde van de server mee | `server.mjs:2104` |
| uitrol-en-bewaking (`scripts/`) | `scripts/ai-meting.mjs` telt de meetregels op; `scripts/mail.mjs` maakt de VAPID-sleutels | `scripts/ai-meting.mjs:1-2`, `scripts/mail.mjs:51-59` |

## Wat deze module van andere modules gebruikt

| Module | Wat | Vindplaats |
|---|---|---|
| server (`hulp.mjs`, `db.mjs`) | `vlag` voor de vlag van de vraag-push; `openDb` in de twee scripts | `push.mjs:12`, `ai-route.mjs:216`, `privacyfilter.mjs:253` |
| geheimen-en-koppelingen (`geheimen.mjs`) | `leesGeheim` en `zetGeheim` voor de sleutels van de routes | `ai-route.mjs:110`, `ai-route.mjs:195` |
| werknemers-en-locatie (`locatie/routes.mjs`) | `inRust` voor de rust van de eigenaar | `push.mjs:13`, `push.mjs:107`, `push.mjs:120` |
| De modules van mail | `pushRonde` leest hun tabellen (zie [gegevens](../gegevens.md)) | `push.mjs:124-145` |
| De modules van klanten en producten | `bouwFilter` leest `klant`, `klant_contact` en `product` | `privacyfilter.mjs:223-225` |
| identiteit | `ruimOp` wist `sessie` en `inlog_fout`; `bouwFilter` leest `gebruiker` | `achtergrond.mjs:272-273`, `privacyfilter.mjs:225` |

Binnen de module: `ai-route.mjs` importeert `telModel` uit `achtergrond.mjs` alleen in de proef (`ai-route.mjs:142`); de toets van `achtergrond.mjs` leest de bron van alle startbestanden (`achtergrond.mjs:489-507`).

## Claude (MCP)

Deze module heeft geen eigen MCP-tools: in de vier bronbestanden staat geen definitie van een tool en [inventaris/mcp-tools.md](../../../../inventaris/mcp-tools.md) noemt geen van de vier bestanden. Het lezen van een chatgesprek voor een koppeling gaat wel door `filterStap` (`chat/routes.mjs:252`); die route hoort bij de module chat-en-teambord.
