# Achtergrond en AI: koppelingen naar buiten

**Module:** [Achtergrond en AI](../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Waarheen | Wat erheen gaat | Wat terugkomt | Vindplaats |
|---|---|---|---|
| De pushdienst van de browser van een toestel: een van de vier hosts in `PUSHDIENSTEN` of een host die eindigt op `.notify.windows.com` | Een versleuteld bericht met titel, regel, link, tag en knoppen; een VAPID-kop met het contactadres | Een statuscode; de module maakt er een stand van | `push.mjs:15`, `push.mjs:81-83`, `push.mjs:91` |
| De CLI van het model op de server (`claude`) | Alleen in de proef van ACH-20: twee vaste teksten zonder gegevens van het portaal, met de omgeving van de route | De regels `stream-json`: het begin, het resultaat, het gebruik | `ai-route.mjs:143-164` |
| De leverancier van het model, via de CLI | De module bepaalt met omgevingsvariabelen welke toegang de CLI gebruikt: de login op de server, een API-sleutel of Bedrock in `eu-central-1`. De prompts zelf gaan vanuit de startfuncties van andere modules | Het antwoord gaat naar die startfuncties | `ai-route.mjs:48-59`, `ai-route.mjs:93-98` |
| De geheimenstore op de server | De sleutels `anthropic` en `bedrock` bij het zetten | De sleutels `vapid`, `anthropic`, `bedrock` bij het lezen | `ai-route.mjs:110`, `ai-route.mjs:199`, `ai-route.mjs:209`, `server.mjs:1728` |

Het privacyfilter zelf roept niets buiten het proces aan: het bestand heeft bovenaan geen imports en gebruikt alleen de database (`privacyfilter.mjs:18`, `privacyfilter.mjs:222-225`).

Wat volgens het commentaar buiten het filter blijft: namen in foto's, audio en sessies van Claude Code (`privacyfilter.mjs:15`).

Niet vastgesteld: welke gegevens de CLI zelf naast de prompt meestuurt en waar de leverancier ze verwerkt; dat ligt buiten de repo `[onbekend]`.
