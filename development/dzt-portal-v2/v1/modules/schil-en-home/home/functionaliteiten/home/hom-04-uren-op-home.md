# HOM-04 Uren op Home: vandaag, de weekmeter en de vorm

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een kaart met de uren van vandaag, het weektotaal tegen de norm en de vorm: hoeveel van de laatste vijf werkdagen vol waren. Met een knop naar de Uren-app.
- **Stand in v1:** aan (`portaal/portaal.js:310-321`). `[gecontroleerd]`.
- **Wie:** Wie `uur.eigen` heeft (`portaal/portaal.js:255-256`).
- **Schermen:** Home. Voor de eigenaar in de rustige Home alleen groot na 16:00 als er vandaag nog niets geschreven is, anders één smalle regel (`portaal/portaal.js:466-467`).
- **Routes, functie of taak:** Geen eigen route. Leest `GET /api/weken?van=&tot=&gebruiker=` en `GET /api/uren?van=&tot=&gebruiker=` over de laatste twaalf dagen (`portaal/portaal.js:249`, `portaal/portaal.js:255-256`).
- **Regels:** De norm per dag is de weeknorm gedeeld door vijf; zonder weeknorm rekent het scherm met 2400 minuten (`portaal/portaal.js:312`). De vorm telt de laatste vijf dagen voor vandaag die geen zaterdag of zondag zijn (`portaal/portaal.js:313`). Een dag is vol als de minuten de dagnorm halen (`portaal/portaal.js:314`). De meter stopt bij 100 procent (`portaal/portaal.js:318`). In Vandaag te doen staat op een werkdag een regel met wat nog te schrijven is (`portaal/portaal.js:386`, `portaal/portaal.js:412`).
- **Gegevens:** Leest via de routes van de module Uren; schrijft niets.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `held`, `norm`, `dagen`, `vol` | `portaal/portaal.js:315`, `portaal/portaal.js:312-314` |
| `urenGroot`, `urenSmal` | `portaal/portaal.js:466-467` |
| `nogUren` | `portaal/portaal.js:386` |
