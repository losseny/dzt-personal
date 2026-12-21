# Gedeeld uit WhatsApp: offline en toestellen

**Module:** [Gedeeld uit WhatsApp](gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Toestellen

- **iPhone:** een opdracht "Naar DZT" met een eigen sleutel per toestel in `deel_toestel` (`migraties/1152-deel.sql:4-9`). De sleutel wordt op de server gemaakt en ingetrokken met `scripts/deel.mjs` (DEL-11). Een ingetrokken sleutel geeft hetzelfde antwoord als een route die niet bestaat (`deel/routes.mjs:32-33`, `deel/toets.mjs:77`).
- **Android:** de Werk-app staat via `share_target` in het deelmenu (`werk/werk.webmanifest:16-20`); de app gebruikt de gewone aanmelding (DEL-02).

## Wat er op het toestel staat

| Wat | Waar | Vindplaats |
|---|---|---|
| Een bericht dat zonder verbinding gedeeld is, met als omschrijving de eerste 80 tekens | De wachtrij van de Werk-app | `werk/offline.js:34`, `werk/offline.js:308` |
| De gedeelde tekst in het adres (`?title=`, `?text=`, `?url=`) tot hij bewaard of in de wachtrij is | Het adres van de pagina | `werk/scherm.js:4980-4981` |
| Aanpassingen in het formulier van een voorstel | Alleen in het geheugen van de pagina (`gedeeldConcept`) | `werk/scherm.js:925` |

De lijst `GET /api/gedeeld` wordt niet op het toestel bewaard (`werk/offline.js:42`, `werk/toets-offline.mjs:28`).

## De wachtrij

- Alleen `POST /api/gedeeld` mag wachten; Maak ticket, Weg en Opnieuw alleen met verbinding (`werk/offline.js:34`, `werk/toets-offline.mjs:18-20`).
- Bij het versturen gaan het account (`x-dzt-als`) en de tijd van schrijven (`x-dzt-geschreven`) mee (`werk/offline.js:315`). De server weigert een verzoek voor een ander account met 409 (`server.mjs:1142-1145`) en neemt de tijd alleen als die binnen 14 dagen ligt (`server.mjs:1123`).
- Wat wacht, staat op `#uitbak` met het label `Gedeeld` (`werk/scherm.js:154`).
- Een botsing kan er niet zijn: het verzoek maakt altijd een nieuw bericht (`deel/routes.mjs:102`). Hoe de wachtrij een mislukt verzoek toont, hoort bij de module `werk-scherm` en is niet gelezen.

## De iPhone zonder verbinding

In de code is niets gevonden dat een bericht van de iPhone-opdracht bewaart als er geen verbinding is; de opdracht zelf staat buiten de repo `[onbekend]`.
