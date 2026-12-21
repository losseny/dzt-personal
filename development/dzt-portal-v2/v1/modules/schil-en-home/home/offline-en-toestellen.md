# Home: offline en toestellen

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Zie ook HOM-33 tot en met HOM-35 en HOM-22.

## Wat er op het toestel staat

| Wat | Waar | Wanneer | Vindplaats |
|---|---|---|---|
| De schil van Home (`/portaal.js`, `/inbox.js`, `/dzt-app.css`, `/dzt-schil.js`, het logo, `/mailweergave.js`, het manifest, iconen en lettertypen) | De cache `dzt-portaal-1` | Als de werker van Home is geregistreerd | `portaal/sw.js:29-30` |
| Een lege cache als teken dat offline aan staat | `dzt-portaal-aan` | Met `portaal_offline` in `GET /api/ik` | `portaal/portaal.js:40` |
| De laatste antwoorden van een vaste lijst paden | Door `dztOffline` (module schil); hoe en hoe lang is daar beschreven | Met de schakelaar aan | `portaal/portaal.js:12-13` |
| De gekozen vorm van Home, Later bij Meldingen | `localStorage` | Altijd | `portaal/portaal.js:221`, `portaal/portaal.js:1249` |

De lijst van paden die Home zonder verbinding mag tonen: `/api/ik`, `/api/mijnwerk`, `/api/learning` (ook met `?kort=1`), `/api/seizoen`, `/api/jedag`, `/api/inbox`, `/api/profiel`, `/api/eigentodo`, `/api/feedback`, `/api/weken` en `/api/uren` voor één gebruiker en een periode, `/api/agenda` met `werktijd=1` (`portaal/portaal.js:12-13`). Niet in de lijst: Open, de projecten, de feedback van het team, profielen van collega's, de eigenaarsblokken, Notities, HR, Strategie, Offertes, Kansen, `/api/sectie` en `/api/volgende`.

## Wat Home klaarzet voor de andere modules

Met de schakelaar aan registreert Home op het pad `/` de werkers `/portaal-sw.js` (scope `/`), `/learning-sw.js` (scope `/learning`, niet voor finance, partner, marketing en klant), `/werk-sw.js` (scope `/werk`, met `werk.gebruiken` of `werk.eigen`) en `/uren-sw.js` (scope `/urenapp`, met `uur.eigen`) (`portaal/portaal.js:39-45`). Home vraagt vaste opslag aan (`portaal/portaal.js:35`), laat `dztOffline.wachtrijen` de wachtrijen van Uren en Service versturen (`portaal/portaal.js:33`) en ververst de bewaarde kennisartikelen (`portaal/portaal.js:37`).

## Uitzetten

Zegt de server dat de schakelaar uit staat, dan verwijdert Home de caches `dzt-portaal-aan`, `dzt-portaal-1` en `dzt-learning-1` en schrijft de werkers van Home en Learning uit, maar alleen als er geen pushabonnement op die werker zit (`portaal/portaal.js:19-31`). De werkers van Service en Uren blijven (`portaal/portaal.js:22-23`). Dit gebeurt alleen als Home met een echt antwoord op `/api/ik` opent (`portaal/portaal.js:17`).

## Zonder verbinding

- Lukt `GET /api/ik` niet en is er geen kopie, dan staat er dat Home nog niet op het toestel staat (`portaal/portaal.js:2764`).
- Een scherm dat niet op het toestel staat, meldt dat (`portaal/portaal.js:2809`).
- Stil verversen gebeurt niet zonder verbinding (`portaal/portaal.js:2823`, `portaal/portaal.js:2479`).
- Schrijven vanaf Home (de weg-rij, Mijn todo's, aanwezigheid) heeft geen eigen wachtrij in dit bestand; of `api` in de schil zulke verzoeken laat wachten is daar beschreven `[onbekend]`.
- Een botsing bij schrijven komt terug als 409 met een melding (`portaal/portaal.js:1157`, `portaal/portaal.js:2271`).

## Pushmeldingen

De werker van Home toont elk pushbericht dat op de scope `/` binnenkomt (`portaal/sw.js:9-17`). De kaart Meldingen op dit toestel abonneert het toestel juist op de werker van Uren met scope `/urenapp` (`portaal/portaal.js:1242`, `portaal/portaal.js:1265`). Het commentaar legt uit dat de werker van Home alleen oude abonnementen op `/` overneemt (`portaal/sw.js:4-8`).

## Beginscherm

Het manifest staat in `portaal/portaal.webmanifest`; de pagina heeft ook de Apple-velden voor het beginscherm (`portaal/portaal.html:4`). Op een iPhone of iPad buiten het beginscherm toont de kaart Meldingen een stappenplan (`portaal/portaal.js:1250-1254`). Profiel toont of de app op het beginscherm staat en of de opslag vast is (`portaal/portaal.js:1337-1343`).
