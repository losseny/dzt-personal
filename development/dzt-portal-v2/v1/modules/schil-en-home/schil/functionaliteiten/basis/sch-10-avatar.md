# SCH-10 De avatar: profielfoto of initialen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een rond vakje met de profielfoto van een persoon of, zonder foto, zijn initialen.
- **Stand in v1:** aan; geen flag (`dzt-schil.js:592-604`). `[gecontroleerd]`.
- **Wie:** geen recht in dit script; de foto komt van `GET /api/profielfoto/:id` van de module profiel-en-team.
- **Schermen:** geen eigen scherm; gebruikt in de kop (SCH-19), in het zoekvenster (SCH-25) en door andere modules.
- **Routes, functie of taak:** geen eigen route. `window.dztAvatar(p, klasse)` (`dzt-schil.js:592`).
- **Regels:** met `foto` en `id` een afbeelding van `/api/profielfoto/<id>?v=<stempel>` (`dzt-schil.js:596-598`); laadt die niet, dan de initialen (`dzt-schil.js:600`). De initialen zijn de eerste letter van de eerste twee woorden van de naam, of een vraagteken (`dzt-schil.js:595`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden (gezocht op `dztAvatar` in de toetsbestanden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztAvatar` | `dzt-schil.js:592` |
