# WNL-02 De hook van Claude Code stuurt een sein

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op een computer met Claude Code draait bij bepaalde gebeurtenissen van een sessie een klein script. Het zet de gebeurtenis om in een kort bericht (een sein) en stuurt dat naar het portaal. Zo weet het bord wat elke sessie doet.
- **Stand in v1:** aan zodra de hook in `~/.claude/settings.json` staat (`werknemers/hook.mjs:3`). Die instelling staat buiten de repo; of en op welke computers de hook staat is `[onbekend]`.
- **Wie:** elke computer met een sleutel in `~/.claude/werkplek-sleutel` (`werknemers/hook.mjs:80`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** stuurt `POST /api/werknemers/sein` (`werknemers/hook.mjs:91-93`, zie [WNL-03](wnl-03-het-portaal-ontvangt-een-sein.md)). Functies `seinVan` (`werknemers/hook.mjs:43-74`), `sessieVan` (`werknemers/hook.mjs:25-33`), `branchVan` (`werknemers/hook.mjs:35-38`), `main` (`werknemers/hook.mjs:76-94`).
- **Regels:**
  - Van gebeurtenis naar soort (`werknemers/hook.mjs:46-70`): `SessionStart` wordt `start`; `UserPromptSubmit` wordt `vraag`; `Notification` wordt `wacht`, maar alleen met `notification_type` `permission_prompt` of het woord "permission" in de tekst (`werknemers/hook.mjs:48`); `PreToolUse` van `AskUserQuestion` wordt `wacht`; `PostToolUse` van `AskUserQuestion` wordt `verder`; `PostToolUse` van `update_plan` of `TodoWrite` wordt `plan`; `PostToolUse` van `wrap_up` wordt `afsluiting`; `PreCompact` wordt `compact`; `Stop` wordt `klaar`; `SessionEnd` wordt `einde`. Elke andere gebeurtenis of ander gereedschap: niets versturen (`werknemers/hook.mjs:71`).
  - Het plan: van `update_plan` de velden `items` (hooguit 30), `advance`, `done` (hooguit 30) en `start`; een leeg plan stuurt niets (`werknemers/hook.mjs:52-60`). Van `TodoWrite` de `todos` als `items`, hooguit 30 (`werknemers/hook.mjs:61`). Per taak alleen `content` (tot 200 tekens) en `status` (`werknemers/hook.mjs:40`).
  - De afsluiting van `wrap_up`: `recap` tot 600 tekens, `ask` tot 200 tekens en van hooguit drie knoppen alleen het label tot 40 tekens (`werknemers/hook.mjs:62-66`).
  - Wat verder meegaat: het sessie-id, de titel uit `~/.claude/sessions/<pid>.json` tot 120 tekens, de computernaam tot 40 tekens, alleen de laatste naam van de map tot 80 tekens, de branch tot 80 tekens en de Remote Control-id als `link` als die de vorm `session_…` heeft (`werknemers/hook.mjs:25-33`, `werknemers/hook.mjs:72-73`). De vraag van de gebruiker, de antwoorden, de uitvoer van gereedschap en bestanden gaan niet mee (`werknemers/hook.mjs:7-8`; toets `werknemers/toets.mjs:62-65`).
  - De branch wordt alleen bij `SessionStart` en `UserPromptSubmit` gelezen, met `git rev-parse` en een time-out van 1500 ms (`werknemers/hook.mjs:36`, `werknemers/hook.mjs:82`).
  - Het adres: `DZT_WERKNEMERS_URL`, anders `url` uit `~/.claude/werkplek.json`, anders `http://127.0.0.1:8096` (`werknemers/hook.mjs:86-88`). Alleen over https of onversleuteld naar de eigen computer; anders stuurt de hook niets (`werknemers/hook.mjs:90`).
  - Staan `cf_id` en `cf_secret` in `~/.claude/werkplek.json`, dan gaan de koppen van een service token van Cloudflare Access mee (`werknemers/hook.mjs:85`, `werknemers/hook.mjs:93`).
  - De sleutel gaat in de kop `x-dzt-werkplek` (`werknemers/hook.mjs:92`).
  - Faalt altijd stil: het verzoek wacht hooguit 2000 ms, het proces stopt na 2500 ms en altijd met exitcode 0; een fout komt alleen in de console als `DZT_WERKNEMERS_DEBUG` gezet is (`werknemers/hook.mjs:93`, `werknemers/hook.mjs:96-98`).
- **Gegevens:** geen tabellen. Leest op de computer `~/.claude/sessions/*.json`, `~/.claude/werkplek-sleutel` en `~/.claude/werkplek.json`.
- **Toets:** `werknemers/toets.mjs:57-78` (`seinVan`), `werknemers/toets.mjs:80-86` (de hook als proces faalt stil).
- **Zekerheid:** `[gecontroleerd]` voor de code; de installatie op de werkplekken is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `seinVan` | `werknemers/hook.mjs:43` |
| `sessieVan`, `branchVan` | `werknemers/hook.mjs:25`, `werknemers/hook.mjs:35` |
| `main`, adres en koppen | `werknemers/hook.mjs:76-94` |
| Stil falen | `werknemers/hook.mjs:96-99` |
