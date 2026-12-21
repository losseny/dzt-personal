# SAM-03 Overdracht tussen Codex en Claude (`docs/overdracht/`)

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een aanvraag aan de backend of een opgeleverde UI-wijziging is één bestand `docs/overdracht/<JJJJ-MM-DD>-<onderwerp>.md`, geschreven in de branch van wie het schrijft; het antwoord komt onderaan hetzelfde bestand (`docs/overdracht/README.md:3-4`, `docs/overdracht/README.md:44-49`).
- **Stand in v1:** de map bestaat met de vorm in `README.md` en vijf notities op het meetpunt: één van Codex (`docs/overdracht/2026-12-16-ai-overzicht.md:3`) en vier van Claude (`docs/overdracht/2026-12-18-eigenaarslot.md:3`, `docs/overdracht/2026-12-18-uren-per-taak.md:3`, `docs/overdracht/2026-12-19-command-naar-portaal.md:3`, `docs/overdracht/2026-12-19-verlof.md:3`). `[gecontroleerd]`.
- **Wie:** beide agents; de eigenaar van het portaal kan meelezen (`docs/AI_COLLABORATION.md:45-47`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route. Het pad `docs/overdracht/<naam>.md` staat in `FRONTEND` (`codex/publicatie.mjs:14`): een overdrachtsnotitie mag mee in een publicatie van Codex.
- **Regels:** de vorm van een aanvraag: scherm en gedrag, wat nodig is van de server, wie het mag zien, open vragen (`docs/overdracht/README.md:6-25`). De vorm van een oplevering: wat en waarom, schermen met screenshots, toetsen, niet getest, een regel voor de release note (`docs/overdracht/README.md:27-42`). Geen klantnamen, echte adressen, bedragen of geheimen (`docs/overdracht/README.md:4`). Een overdrachtsnotitie hoort bij Klaar (`AGENTS.md:98`). `[alleen documentatie]`: de code controleert de vorm of het bestaan van een notitie niet.
- **Gegevens:** geen tabellen.
- **Toets:** `codex/toets.mjs:5` (een pad in `docs/overdracht/` telt als frontend); verder geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor de map, de vorm en de vijf notities; of elke wijziging een notitie kreeg, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De vorm | `docs/overdracht/README.md:6`, `docs/overdracht/README.md:27`, `docs/overdracht/README.md:44` |
| De afspraak | `docs/AI_COLLABORATION.md:43-47`, `AGENTS.md:83-87` |
| Het pad in `FRONTEND` | `codex/publicatie.mjs:14` |
