# Achtergrond en AI: flags en instellingen

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen en instellingen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `cc.push.vraag` (`feature_flag`) | De vraag-push van ACH-32 | uit | `migraties/117-push-vraag.sql:24-25`, `push.mjs:118` |
| `ai.route` (`instelling`) | De stand van de AI-route: `max`, `api`, `bedrock` of `uit`; ook `vorige`, `regio`, `modellen` | geen rij; zonder rij `max` | `ai-route.mjs:115`, `ai-route.mjs:74`, `ai-route.mjs:218` |
| `privacyfilter` (`instelling`) | De stand van het filter: `uit`, `schaduw` of `aan` | geen rij; zonder rij `uit` | `privacyfilter.mjs:238-239`, `privacyfilter.mjs:266` |
| `achtergrond` (`instelling`) | Geen schakelaar: de bewaarde stand van de taken | geen rij; zonder rij een leeg register | `achtergrond.mjs:139` |

De vlaggen van de andere rondes die pushen (`cc.push.stil`, `cc.push.dossier`, `cc.push.opvolging`, `learning.push`, `seizoen.push`, `werk.push` en hun schaduwvarianten) horen bij de modules van die rondes; zie [inventaris/vlaggen.md](../../../inventaris/vlaggen.md).

## Omgevingsvariabelen en geheimen

| Naam | Waarvoor | Vindplaats |
|---|---|---|
| `CLAUDE_BIN` | Het pad van de CLI voor de proef van een route | `ai-route.mjs:143` |
| `USERPROFILE`, `HOME` | De thuismap waar de proef de CLI zoekt | `ai-route.mjs:143` |
| Geheim `vapid` | Het sleutelpaar voor push (JSON met `publiek` en `prive`) | `server.mjs:1728`, `scripts/mail.mjs:53-55` |
| Geheim `anthropic` | De API-sleutel van de route `api` | `ai-route.mjs:119`, `ai-route.mjs:209` |
| Geheim `bedrock` | De sleutel van de route `bedrock` | `ai-route.mjs:119`, `ai-route.mjs:199` |

Waarden van geheimen zijn niet overgenomen. De variabelen die de module zelf aan de CLI meegeeft staan in `ai-route.mjs:31-33`, `ai-route.mjs:50-51` en `ai-route.mjs:59`.

## Vaste grenzen in de code

| Grens | Waarde in de code | Vindplaats |
|---|---|---|
| Langste looptijd van een ronde | het grootste van drie intervallen en een uur | `achtergrond.mjs:136` |
| Eerste ronde van een taak met een interval boven een uur | `60e3` na het aanmelden | `achtergrond.mjs:136`, `achtergrond.mjs:196` |
| Verschuiving voor de eerste tik | 0 tot het kleinste van het interval en `60e3` | `achtergrond.mjs:200` |
| Bewaren van de stand | elke `60e3` | `achtergrond.mjs:226` |
| Een verdwenen taak uit de stand | na 30 dagen zonder poging | `achtergrond.mjs:218` |
| Lengte van een foutcode | 80 tekens | `achtergrond.mjs:160`, `achtergrond.mjs:166` |
| Hangt | bezig langer dan het grootste van drie intervallen en 10 minuten | `achtergrond.mjs:122` |
| Loopt niet meer | geen ronde in het grootste van twee intervallen en 10 minuten | `achtergrond.mjs:123-124` |
| Oranje | een fout in de laatste 24 uur | `achtergrond.mjs:132` |
| Telling van het model | de laatste 7 kalenderdagen | `achtergrond.mjs:90`, `achtergrond.mjs:109` |
| `wekNa` | hooguit 20 keer kijken met 250 milliseconden ertussen | `achtergrond.mjs:256-258` |
| Opruimen | bonnen na 90 dagen, foute inlogpogingen na 1 dag, afgekeurde webaanvragen na 100 dagen | `achtergrond.mjs:271-274` |
| Verversen van route en filter | elke `10 * 60e3` | `server.mjs:1746`, `server.mjs:1749` |
| Regio van Bedrock | `eu-central-1` | `ai-route.mjs:25` |
| Time-out van een proefaanroep | `120e3` | `ai-route.mjs:151` |
| Uitvoer van een proefaanroep | gestopt boven `4e6` tekens | `ai-route.mjs:152` |
| Lengte van een Bedrock-sleutel bij invoer | minstens 20 tekens | `ai-route.mjs:199` |
| Lengte van een code in het log van de route | 40 tekens | `ai-route.mjs:104-105`, `ai-route.mjs:120` |
| Lengte van een naam voor het filter | hooguit 200 tekens | `privacyfilter.mjs:88` |
| Witruimte of leestekens tussen de woorden van een naam | hooguit 6 tekens | `privacyfilter.mjs:50` |
| Stille uren | voor 8 uur en vanaf 20 uur | `push.mjs:16` |
| Vraag-push | 3 per ronde, 12 per dag, vragen van hooguit 12 uur oud | `push.mjs:16`, `push.mjs:132` |
| Geldigheid van de VAPID-kop | 12 uur | `push.mjs:38` |
| Pushverzoek | `TTL: 3600`, time-out `20_000` | `push.mjs:70`, `push.mjs:82` |
| Endpoint en naam van een toestel | 1000 en 60 tekens | `push.mjs:89`, `push.mjs:95` |
| Titel en regel van de vraag-push | 60 en 120 tekens | `push.mjs:155` |

## Op het toestel

De module zelf bewaart niets op het toestel. De inschrijving voor push maakt de browser; het tonen doet de servicewerker van de schil (`sw.js:88-99`).
