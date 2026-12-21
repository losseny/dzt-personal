# PRV-24 Leren: een vraag stellen over een stuk

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het lezen stelt de eigenaar een vraag over het stuk; een model antwoordt, toegepast op het bedrijf. Eerdere vragen over
  hetzelfde stuk gaan mee.
- **Stand in v1:** achter de flags `cc.groei` en `groei.leren` (beide false). Gebruikt een model (Claude via de CLI, `sonnet`).
- **Wie:** de eigenaar, op een eigen klik.
- **Schermen:** Learning, de CEO-route (`learning.js:927`, module Learning).
- **Routes, functie of taak:** `POST /api/leren/:id/vraag` (`groei/leren.mjs:583-605`); `beantwoordVraag` (`groei/leren.mjs:354-366`),
  `vraagPrompt` (`groei/leren.mjs:298`), `keurAntwoord` (`groei/leren.mjs:335`), `echteVraagKort` (`groei/leren.mjs:367-370`).
- **Regels:**
  - Een Idempotency-Key (uuid) is verplicht en wordt de sleutel van de rij; dezelfde sleutel geeft de bestaande vragen terug, bij een
    ander stuk 409 (`groei/leren.mjs:585`, `groei/leren.mjs:592-593`). Geen bon (`server.mjs:1137`).
  - Vraag 2 tot 1000 tekens, geen andere velden (`groei/leren.mjs:587-588`).
  - Hooguit 30 vragen per dag, daarna 429 (`groei/leren.mjs:285`, `groei/leren.mjs:596-597`).
  - Naar het model gaan alleen de tekst van het stuk, een vast profiel van het bedrijf, de vraag en hooguit zes eerdere vragen over
    hetzelfde stuk (`groei/leren.mjs:285`, `groei/leren.mjs:373-376`, `groei/leren.mjs:598`).
  - Twee pogingen met keuring; lukt het niet, dan een vaste melding met de code (`groei/leren.mjs:354-365`); is het model onbereikbaar,
    dan 503 (`groei/leren.mjs:600`).
  - Het antwoord wordt tot 8000 tekens bewaard (`groei/leren.mjs:601`); een afgekeurd antwoord gaat niet mee als eerdere vraag
    (`groei/leren.mjs:375`).
  - Het modelantwoord loopt binnen de transactie van de mutatie (`groei/leren.mjs:582`).
- **Gegevens:** leest `personal_groei.leer_stuk`, `leer_vraag`; schrijft `personal_groei.leer_vraag`.
- **Toets:** `groei/toets.mjs:138`, `groei/toets.mjs:454`.
- **Zekerheid:** `[gecontroleerd]`; de prompt en de keuring zijn niet regel voor regel nagelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/leren/:id/vraag'` | `groei/leren.mjs:583` |
| `beantwoordVraag`, `vraagPrompt`, `keurAntwoord`, `VRAAG_SQL` | `groei/leren.mjs:354`, `298`, `335`, `373` |
