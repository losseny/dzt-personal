# Marketing en content: open vragen en niet onderzocht

**Module:** [Marketing en content](marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Staat de flag `marketing` in productie aan? Wie zijn er lid? Is er een account met de rol `marketing`?
- Heeft de rol `marketing` in productie rechten in `rol_permissie`? Het commentaar zegt van niet (`migraties/1160-marketing.sql:6-7`).
- Is de import uit Notion gedraaid en is Notion nog de bron, of is het portaal nu de bron?
- Wordt de Content Hub gebruikt? Staat `content` aan, staat ffmpeg op de server en welke weg schrijft uit: de Whisper-API of lokaal?
- Hoe staat het met fase 3 van het plan (een eigen LinkedIn-koppeling) en de push bij een melding (`CLAUDE.md:2771`, `CLAUDE.md:2780`)?
- Wat kwam er uit de opdracht in `docs/overdracht/2026-12-16-ai-overzicht.md:13` om de marketingstroom te controleren?
- Wie ziet het sectiedashboard Bedrijf met de tegel Marketing?

Buiten de code:

- De plannen `plannen/marketing-in-portaal-11nov.md`, `plannen/content-hub-9nov.md` en `plannen/video-editor-28nov.md` staan buiten de repo en zijn niet gelezen.
- Het losse gereedschap video-editor (`bewerk.py`) staat buiten de repo (`content/media.mjs:64-67`).

Niet onderzocht:

- `drive.mjs` buiten `toegang` en `lijstMetPad`; `mail/notion-todo.mjs` (`maakNotion`); `kantoor/werkwoord.mjs` (`jsonUit`); `kantoor/feedback.mjs`; `/inbox.js`; `sw.js` buiten de tak voor delen; `dzt-schil.js` buiten de regels over Marketing; `sectie/sectie.mjs` buiten de functie `bedrijf`.
- Op welke adressen Marketing en de Content Hub bereikbaar zijn naast `app.` en `portal.`.
- De toetsbestanden regel voor regel.
