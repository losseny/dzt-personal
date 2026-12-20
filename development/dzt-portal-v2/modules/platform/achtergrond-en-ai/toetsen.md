# Achtergrond en AI: toetsen

**Module:** [Achtergrond en AI](achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

"In de keten" betekent: de stap staat in het script `toets:keten` (`package.json:18`).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `achtergrond.mjs --toets` (`achtergrond.mjs:278-509`; ook `toets:achtergrond`, `package.json:123`) | ja | Het oordeel per taak; nooit twee tegelijk; hangt en loopt niet meer; de stand uit met periodetaken; uitkomst, reeks en modelfout; `legVast`; `wegingStand`; een lijst als uitkomst; de time-out; een lang interval; `wek` en `wekNa`; het bewaren; de telling van het model; de meetregel; elke taak een soort; elke start van de CLI telt; per startbestand het aantal keer `filterStap` |
| `ai-route.mjs --toets` (`ai-route.mjs:250-337`) | ja | `zetRoute` zonder en met sleutel; `modelVoor`; `bedrockEnv`; `zonderRoute`; `metRoute` met de terugval en `zonder`; de stand uit; `laadRoute`; `proefUitkomst`; `foutSoort` |
| `privacyfilter.mjs --toets` (`privacyfilter.mjs:273-419`; ook `toets:privacyfilter`, `package.json:124`) | ja | Maskeren en terugzetten van een voorbeeldmail met verzonnen namen; afgeleiden en ankers; mailkoppen; codes die al in de tekst stonden; stromende tekst; `filterStap` in de drie standen; een fout van het filter; `laadFilter`; de snelheid bij een grote lijst en bij lange rijen tekens |
| `toets.mjs` (`toets.mjs:308-327`) | ja | Het register bewaart en leest zijn stand als de runtime-rol; `ruimOp` wist de oude bon en de verlopen sessies en laat de rest staan |
| `mail/toets.mjs` (`mail/toets.mjs:1032-1095`) | ja | `versleutel`, `keurInschrijving`, `pushRonde`, `stuurPush` naar een nagemaakte pushdienst |
| `locatie/toets.mjs` (`locatie/toets.mjs:249-252`) | ja | `werkStil` en `pushRonde` in de rust |
| `regels/toets.mjs` (`regels/toets.mjs:9`, `regels/toets.mjs:43-78`) | ja | De triggers `achtergrond_rood` en `model_faalt` op een echt register |
| `chat/toets.mjs` (`chat/toets.mjs:148-150`) | ja | Het lezen van een gesprek door het filter |
| `werk/toets-troubleshoot.mjs` (`werk/toets-troubleshoot.mjs:9`) | niet nagegaan | Het filter in Troubleshoot |

De drie eigen toetsen staan in het bestand zelf en draaien met de vlag `--toets` (`achtergrond.mjs:278`, `ai-route.mjs:250`, `privacyfilter.mjs:273`). `push.mjs` heeft geen eigen toetsblok.

Van de toetsen buiten de drie eigen bestanden zijn alleen de koppen van de blokken gelezen.

## Wat de toetsen niet dekken, voor zover te zien

- `proef` in `ai-route.mjs` (het starten van de CLI): alleen `proefUitkomst` heeft een toets (`ai-route.mjs:313-328`).
- De twee blokken voor de opdrachtregel (`ai-route.mjs:193-248`, `privacyfilter.mjs:251-271`).
- `commandLink`, `stilUur` en `gevolgVanPush` hebben in de gelezen delen geen eigen bewering.
- `GET /api/achtergrond` en het scherm `achtergrondTab`: geen toets gevonden in de gelezen delen `[onbekend]`.
- De verschuiving van de eerste tik (`achtergrond.mjs:200`): de toetsen stoppen de timer voor de eerste tik (`achtergrond.mjs:284`).
- De toets op de soort leest alleen `server.mjs` en `kantoor/motor.mjs` (`achtergrond.mjs:491`).
