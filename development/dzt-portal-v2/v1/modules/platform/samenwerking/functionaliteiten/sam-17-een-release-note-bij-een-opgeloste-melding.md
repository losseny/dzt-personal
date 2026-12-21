# SAM-17 Een release note bij een opgeloste feedbackmelding

**Module:** [Samenwerking](../samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** legt de feedbackronde bij een melding het oordeel `opgelost` vast met een commit, dan komt er vanzelf een release note voor het team met de titel "Opgelost uit feedback" en de notitie als enige punt. De melder ziet die note met "Jouw melding" en ziet bij zijn melding de stap Live met de versie.
- **Stand in v1:** aan; geen vlag (`kantoor/feedback-claude.mjs:79-83`). `[gecontroleerd]`.
- **Wie:** de opdrachtregel van de feedbackronde, met de eigenaarsrol (`kantoor/feedback-claude.mjs:90`); het bestand hoort bij de module kantoor-hulp.
- **Schermen:** geen eigen scherm. De note verschijnt in het venster van SAM-15; de versie bij de melding komt uit `kantoor/feedback.mjs:153`.
- **Routes, functie of taak:** `zet` in `kantoor/feedback-claude.mjs:73-85` roept `nieuweRelease` aan (`releases/releases.mjs:50`).
- **Regels:** alleen bij het oordeel `opgelost` met een commit (`kantoor/feedback-claude.mjs:79`). De note is voor het team met `feedback` gelijk aan het id van de melding (`kantoor/feedback-claude.mjs:81`). Weigert `nieuweRelease` de note, bijvoorbeeld om een klantnaam in de notitie, dan blijft het oordeel staan, komt er geen note en staat de fout alleen in het log (`kantoor/feedback-claude.mjs:70-71`, `kantoor/feedback-claude.mjs:81`). De melding is van de gebruiker als zijn id in `release.feedback` staat (`releases/releases.mjs:24`). De versie bij een melding is die van de eerste release die het id noemt (`kantoor/feedback.mjs:153`).
- **Gegevens:** schrijft `release`; leest `release` en `feedback`.
- **Toets:** `releases/toets.mjs:69-86`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zet` | `kantoor/feedback-claude.mjs:73` |
| De versie bij een melding | `kantoor/feedback.mjs:153` |
| `jouw` | `releases/releases.mjs:24` |
