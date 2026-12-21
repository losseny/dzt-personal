# Verslag en opnames: achtergrondtaken

**Module:** [Verslag en opnames](verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `wispr` | regel | `15 * 60e3` | Nieuwe Wispr-meetings van de eigenaar als notitie (VSL-02, VSL-03); `uit` bij vlag uit of niet gekoppeld | `server.mjs:2275-2285`, `achtergrond.mjs:46`, `wispr/lezer.mjs:113` |
| `verslag` | regel | `60e3` | Verslag, taken en recap-voorstel voor hooguit twee meetings (VSL-04 tot en met VSL-07) | `server.mjs:2337-2343`, `achtergrond.mjs:46`, `verslag/verslag.mjs:233` |
| `stemnotitie` | ai | `60e3` | Wachtende stemnotities verwerken, hooguit vijf per ronde (VSL-15); ook direct na ontvangst via `stemNu` | `server.mjs:2314`, `server.mjs:1092-1100`, `achtergrond.mjs:46`, `stemnotitie/routes.mjs:79` |
| `stemnotitie-opruimen` | regel | `24 * 3600e3` | Gemarkeerd of niet verwerkt en niet beoordeeld na 30 dagen wissen (VSL-19) | `server.mjs:2315`, `achtergrond.mjs:46`, `stemnotitie/routes.mjs:141` |
| `idee` | ai | `2 * 60e3` | De oudste idee-opname uitschrijven, uitwerken en naar Drive (VSL-22 tot en met VSL-24) | `server.mjs:2291-2292`, `achtergrond.mjs:40`, `idee/routes.mjs:66` |

Bijzonderheden:

- `stemNu` laat één ronde tegelijk lopen en start er nog één als er intussen iets binnenkwam (`server.mjs:1091-1097`). Zonder `stemModel` doet het niets en geeft de taak `niets` (`server.mjs:1093`, `server.mjs:2314`).
- De taak `wispr` en de taak `verslag` zoeken elke ronde de gebruiker met het e-mailadres `EIGENAAR`; zonder hem `uit` (`server.mjs:2276-2277`, `server.mjs:2338-2339`).
- Het uitschrijven in de taak `idee` draait in een eigen proces met lage prioriteit en een grens van 30 minuten (`idee/spraak.mjs:23-28`); het uitwerken met `vraagClaudeStroom` en een grens van vijf minuten (`server.mjs:2292`).
- De volgorde tussen dossier en verslag: het verslag wacht tot het dossier de notitie las (`verslag/verslag.mjs:239`); het dossier draait als taak `notitie-dossier` elke `30_000` ms (`server.mjs:2325`, module `notities`).
