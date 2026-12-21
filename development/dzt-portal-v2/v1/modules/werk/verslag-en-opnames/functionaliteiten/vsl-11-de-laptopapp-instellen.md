# VSL-11 De laptopapp instellen

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `dzt_stem.py instellen` vult de gebruiker het adres van het portaal, de sneltoets, de laptopsleutel, het Cloudflare-servicetoken en de OpenAI-sleutel in. De geheimen gaan versleuteld in een configuratiebestand op de laptop.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** de gebruiker van de laptop.
- **Schermen:** de terminal (`input`), geen venster.
- **Routes, functie of taak:** `instellen` (`stemnotitie/laptop/dzt_stem.py:212-222`), `lees_config` (`stemnotitie/laptop/dzt_stem.py:64-71`); handleiding `stemnotitie/laptop/LEESMIJ.md:9-42`.
- **Regels:** het bestand is `%APPDATA%\DZT Stem\config.json` (`stemnotitie/laptop/dzt_stem.py:29-30`). Lege invoer houdt de vorige of standaardwaarde (`stemnotitie/laptop/dzt_stem.py:215-216`). De velden `sleutel`, `cf_id`, `cf_geheim` en `openai` worden met DPAPI versleuteld en bij het lezen ontsleuteld (`stemnotitie/laptop/dzt_stem.py:217-220`, `stemnotitie/laptop/dzt_stem.py:67-70`). De OpenAI-sleutel staat alleen op de laptop (`stemnotitie/laptop/LEESMIJ.md:31-32`). `spraak`, `model` en `api_model` zijn alleen met de hand in het bestand te zetten (`stemnotitie/laptop/LEESMIJ.md:40-42`, `stemnotitie/laptop/dzt_stem.py:32`).
- **Gegevens:** alleen het configuratiebestand op de laptop.
- **Toets:** `stemnotitie/laptop/test_dzt_stem.py:104` (DPAPI heen en terug); `instellen` zelf: geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `instellen`, `lees_config`, `STANDAARD` | `stemnotitie/laptop/dzt_stem.py:212`, `stemnotitie/laptop/dzt_stem.py:64`, `stemnotitie/laptop/dzt_stem.py:32` |
