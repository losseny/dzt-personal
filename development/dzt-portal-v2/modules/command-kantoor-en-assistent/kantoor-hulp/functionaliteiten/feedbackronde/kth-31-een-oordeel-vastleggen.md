# KTH-31 Een oordeel van de feedbackronde vastleggen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de ronde legt per melding een oordeel vast: een keuze voor de eigenaar (`dennie`), opgelost met een commit, lukte niet (`kon_niet`) of een vraag aan de melder. Bij opgelost gaat de melding op klaar en komt er een release note; bij opgelost en bij een vraag krijgt de melder een belletje.
- **Stand in v1:** aan als script (`kantoor/feedback-claude.mjs:111-113`). `[gecontroleerd]`.
- **Wie:** lokaal met de databaserol `eigenaar` (`kantoor/feedback-claude.mjs:90`).
- **Schermen:** geen eigen scherm; het oordeel staat in het overzicht van de eigenaar (`FB_OORDEEL`, `portaal/portaal.js:1506`) en, bij opgelost of een vraag, bij de melder (KTH-23).
- **Routes, functie of taak:** `node kantoor/feedback-claude.mjs zet <id> <oordeel> "<notitie>" [commit]` (`kantoor/feedback-claude.mjs:8-10`, `kantoor/feedback-claude.mjs:111-113`); `keurZet` (`kantoor/feedback-claude.mjs:47-55`); `zet` (`kantoor/feedback-claude.mjs:73-85`); `belMelder` (`kantoor/feedback-claude.mjs:63-66`).
- **Regels:**
  - `id` een getal; `oordeel` uit `OORDELEN`; notitie 1 tot 1000 tekens; `opgelost` vraagt een commit van 7 tot 40 hex-tekens (`kantoor/feedback-claude.mjs:16`, `kantoor/feedback-claude.mjs:47-54`).
  - Opgelost mag niet bij een melding die alleen een oordeel mag krijgen (KTH-32, `kantoor/feedback-claude.mjs:74`).
  - Zet `claude_oordeel`, `claude_notitie`, `claude_commit` en `claude_op`; bij opgelost de stand `klaar` (`kantoor/feedback-claude.mjs:75-76`). Een onbekende melding geeft een fout (`kantoor/feedback-claude.mjs:77`).
  - Belletje voor de melder bij opgelost ("Je feedback is opgelost") of een vraag ("Vraag over je feedback"), zonder de tekst van de melding, naar `#feedback` in het portaal, niet voor een melding van de eigenaar; één per melding per soort (`kantoor/feedback-claude.mjs:57-66`, `kantoor/feedback-claude.mjs:78`). Een fout in het belletje houdt het oordeel niet tegen (`kantoor/feedback-claude.mjs:78`).
  - Opgelost met een commit maakt een release note "Opgelost uit feedback" met de notitie als punt en het id van de melding (`nieuweRelease`, module samenwerking); weigert die, dan blijft het oordeel staan (`kantoor/feedback-claude.mjs:69-71`, `kantoor/feedback-claude.mjs:79-83`).
  - Elk `zet` telt in de instelling `feedback.ronde` één oordeel op (`ZET_SQL`, `kantoor/feedback-claude.mjs:44`, `kantoor/feedback-claude.mjs:113`).
- **Gegevens:** schrijft `feedback`, `inbox` (via `inbox_meld`), `release`, `instelling`.
- **Toets:** `kantoor/toets-feedback.mjs:139-183`, `kantoor/toets-feedback.mjs:228-235`; `releases/toets.mjs:10-11`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `OORDELEN`, `keurZet`, `zet`, `belMelder`, `BEL` | `kantoor/feedback-claude.mjs:16`, `kantoor/feedback-claude.mjs:47`, `kantoor/feedback-claude.mjs:73`, `kantoor/feedback-claude.mjs:64`, `kantoor/feedback-claude.mjs:63` |
| `nieuweRelease` (module samenwerking) | `releases/releases.mjs`, import op `kantoor/feedback-claude.mjs:80` |
