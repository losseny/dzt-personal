# NOT-17 De AI-check: vragen en todo's uit een notitie

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een ronde laat een taalmodel een notitie van de eigenaar lezen. Het model stelt hooguit vijf vragen over wat onduidelijk is en vindt todo's; een todo met een deadline gaat volgens het beleid `notitietodo` vanzelf naar Kleine to-do's, zonder deadline wordt het een voorstel.
- **Stand in v1:** niet aangeroepen. `notitieRonde` uit `notitie-ai.mjs` heeft geen aanroeper in de server; `server.mjs:105` importeert een andere `notitieRonde` uit `werk/projectnotitie.mjs`. Het commentaar van de dossierronde zegt dat die "de AI-check van 27 okt" vervangt (`notitie-dossier.mjs:7`, `server.mjs:2324`). Alleen `toets.mjs` roept haar aan (`toets.mjs:2348`). Het scherm toont nog todo's en de bijbehorende tekst (`app.js:2476-2491`, `app.js:2523`). `[gecontroleerd]`
- **Wie:** alleen notities van de eigenaar (`eigenaarId`, `notitie-ai.mjs:92`).
- **Schermen:** geen eigen scherm; de uitkomst staat in de kaarten Vragen en Todo's (zie [NOT-14](not-14-vragen-bij-een-notitie.md) en [NOT-18](not-18-een-todo-voorstel-ja-of-nee.md)).
- **Routes, functie of taak:** `notitieRonde` (`notitie-ai.mjs:87-137`), `aiPrompt` (`notitie-ai.mjs:24-42`), `keurAi` (`notitie-ai.mjs:48-61`), `beleid` (`notitie-ai.mjs:68`), `todoNaarNotion` (`notitie-ai.mjs:71-81`).
- **Regels:** een notitie telt als hij van de eigenaar is, niet privé, niet verwijderd, minstens 40 tekens, twee minuten rust (`RUST_MS`), gewijzigd of met een nieuw antwoord sinds de vorige lezing en niet gekoppeld aan een projectnotitie; hooguit drie per ronde (`notitie-ai.mjs:17`, `notitie-ai.mjs:87`, `notitie-ai.mjs:90-95`). Naar het model gaan titel, tekst, vragen met antwoorden en de namen van klant en project (`notitie-ai.mjs:24-31`). De keuring: hooguit vijf vragen van 6 tot 300 tekens die op een vraagteken eindigen; hooguit vijf todo's; een deadline telt alleen als de zin letterlijk in de notitie of een antwoord staat en de datum tussen vandaag en 366 dagen later ligt (`notitie-ai.mjs:53-59`). Een AI-vraag zonder antwoord die het model niet meer stelt, krijgt `weg_op` (`notitie-ai.mjs:105-107`). Een todo krijgt een vaste sleutel, met deadline op de zin en de datum (`notitie-ai.mjs:110-115`). Beleid `uit`: niets; `schaduw` (beginwaarde): de todo's met deadline krijgen de stand `schaduw`; `aan`: naar Kleine to-do's, hooguit tien per dag (`notitie-ai.mjs:18`, `notitie-ai.mjs:122-135`). Een fout van het model of geen JSON komt in `ai_fout` (`notitie-ai.mjs:99-101`).
- **Gegevens:** leest `notitie`, `project`, `klant`, `notitie_vraag`, `projectnotitie`, `instelling`; schrijft `notitie_vraag`, `notitie_todo`, `notitie` (`ai_rv`, `ai_op`, `ai_fout`, `vragen_op`).
- **Toets:** `toets.mjs:2330-2365`.
- **Zekerheid:** `[gecontroleerd]` voor de code en het ontbreken van een aanroep in `server.mjs`; of een script buiten de gelezen bestanden haar aanroept, is gezocht in `.mjs`- en `.js`-bestanden van de repo zonder treffer.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `notitieRonde`, `aiPrompt`, `keurAi`, `beleid`, `RUST_MS`, `MAX_PER_DAG` | `notitie-ai.mjs:87`, `notitie-ai.mjs:24`, `notitie-ai.mjs:48`, `notitie-ai.mjs:68`, `notitie-ai.mjs:17`, `notitie-ai.mjs:18` |
