# Learning: offline en toestellen

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat er op het toestel staat

| Wat | Waar | Voorwaarde | Vindplaats |
|---|---|---|---|
| De schil van Learning | Cache `dzt-learning-1` via de schilwerker | offline-stand van het portaal aan | `learning/sw.js:8-13`, `learning.js:17-25` |
| De eigen route en een geopend stuk | Kopie van `/api/ik`, `/api/learning`, `/api/learning/<id>` via `dztOffline` | idem | `learning.js:14` |
| Kennisartikelen die de gebruiker koos | Cache-opslag via `dztOffline.kennisZet` | idem en `kennisMag()` | `learning.js:1032-1049`, `dzt-schil.js:246` |
| Uitleg gezien, mijlpalen, laatste export | `localStorage` | geen | `learning.js:299`, `learning.js:491`, `learning.js:1052` |
| Push-abonnement voor de herinnering | De servicewerker `/learning-sw.js` | opt-in op `learning.dztechnologies.dev` | `learning.js:368-409`, `learning/sw.js:25-58` |

Niet op het toestel: de CEO-route, wat een begeleider van zijn stagiairs ziet, de route of een stuk van een ander (`learning.js:9-14`).

## Wachtrij

Learning heeft geen eigen wachtrij voor schrijven. `offlineLearning` roept `dztOffline.wachtrijen(ik, true)` aan, die de wachtrijen van andere modules verstuurt (`learning.js:21`). Schrijven in Learning zonder verbinding: de handeling mislukt met een melding (`learning.js:201`).

## Botsingen

- Een kennislijst van het toestel is alleen lezen: bewerken op een oude kopie zou nieuwere tekst overschrijven (`learning.js:1017-1018`).
- Bewerken zelf heeft geen versiecontrole: de server neemt de laatste schrijver en bewaart de vorige stand in `kennis_versie` (`learning/kennis.mjs:222-238`). Twee mensen tegelijk op hetzelfde artikel: de tweede overschrijft de eerste zonder melding `[gecontroleerd]` in de code; of dit voorkomt `[onbekend]`.

## Twee servicewerkers

- `learning/sw.js` doet de herinnering en sinds de offline-stand ook de schil (`learning/sw.js:1-6`). Op het portaal registreert Learning hem met scope `/learning`, op het eigen adres met `/` (`learning.js:23`, `learning.js:377`).
- Home registreert ook `/learning-sw.js` met scope `/learning`, behalve voor finance, partner, marketing en klant (`portaal/portaal.js:41`; module Home).
