# KTH-34 De feedbackronde zichtbaar in Achtergrond

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een regeltaak in de server leest de laatste run van de feedbackronde en zet de uitkomst als taak `feedback-ronde` in Instellingen › Achtergrond: gelukt, geen oordeel (er stonden meldingen open en er kwam geen enkel oordeel) of niet gedraaid.
- **Stand in v1:** aan; geen flag (`server.mjs:2225-2231`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; zichtbaar in Achtergrond (module platform).
- **Schermen:** Instellingen › Achtergrond (module platform).
- **Routes, functie of taak:** taak `feedback-kijker`, elke `15 * 60e3` ms (`server.mjs:2227`); `rondeStand` (`kantoor/feedback-claude.mjs:36-42`); `legVast('feedback-ronde', …)` (`server.mjs:2229`).
- **Regels:** leest alleen de instelling `feedback.ronde` (`server.mjs:2228`). Zonder run geeft de taak `nooit` (`server.mjs:2230`). Een run is na 30 minuten klaar: code `null` (gelukt), of `geen_oordeel` als `open` meer dan nul was en `zet` nul (`kantoor/feedback-claude.mjs:39`). Na drie uur zonder nieuwe run één keer `niet_gedraaid`, met als tijdstip de run plus drie uur (`kantoor/feedback-claude.mjs:40`). Soort: `feedback-kijker` is `regel`, `feedback-ronde` is `ai` (`achtergrond.mjs:48`).
- **Gegevens:** leest `instelling`.
- **Toets:** `kantoor/toets-feedback.mjs:236-243`; `achtergrond.mjs:381-389`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `elke('feedback-kijker', …)` | `server.mjs:2227` |
| `rondeStand` | `kantoor/feedback-claude.mjs:36` |
| `SOORT` | `achtergrond.mjs:48` |
