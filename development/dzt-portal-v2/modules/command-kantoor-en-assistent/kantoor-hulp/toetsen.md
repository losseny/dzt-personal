# Kantoor-hulp: toetsen

**Module:** [Kantoor-hulp](kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Alle vijf eigen toetsbestanden staan in `toets:keten` (`package.json:18`). Gelezen: de koppen van de blokken, niet elke bewering.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `kantoor/toets-dossier.mjs` | ja (`npm run toets:dossier`, `package.json:117`) | Werkdagen (`:8-20`); verzending en antwoord op het nummer (`:77-94`); opvolgen in schaduw en aan, als voorstel (`:95-113`); de handmatige weg via het Kantoor (`:114-120`); bellen en streefdatum met stille uren en rust (`:121-134`); de lijst (`:135-139`); de calculator vult het dossier (`:140-157`); handmatig koppelen en de 403 (`:158-181`); "Je wacht op" (`:183-190`) |
| `kantoor/toets-offerte.mjs` | ja (`npm run toets:offerte-binnen`, `package.json:114`) | Herkennen met vaste regels (`:12-27`); keuren (`:28-54`); melding en push tegen een database, ook het privé-gesprek en een nieuwe versie (`:55-115`); de klik met de calculator en een verzonnen prijs (`:116-131`); Achtergrond en daglimiet (`:132-141`) |
| `kantoor/toets-prijsaanvraag.mjs` | ja (`npm run toets:prijsaanvraag`, `package.json:115`) | Herkennen (`:33-46`); mailacties (`:47-56`, module mail); keuren (`:57-90`); offertewijziging (`:91-132`, module mail); de keten tegen de database (`:133-214`); de melding, de klik, adres onbekend, al gedaan, zonder klant, al een prijsaanvraag, keuring, beleid op pauze, merken, voorgekozen klant (`:215-358`); offertewijziging tegen de database (`:360-441`, module mail) |
| `kantoor/toets-feedback.mjs` | ja (`npm run toets:feedback`, `package.json:94`) | Puur (`:11`); agent en velden (`:38-42`); melding met screenshot, uuid, indeling (`:43-57`); de oude knop (`:58-62`); check-in (`:63-71`); wie ziet wat (`:72-86`); belletje (`:87-108`); stand en besluit (`:109-126`); antwoord (`:127-134`); screenshot (`:135-138`); terugkoppeling aan de melder (`:139-147`); alleen een oordeel (`:148-165`); de eigenaar zelf (`:166-173`); kapotte inbox (`:174-183`); check-in van de week (`:184-222`); RLS (`:223-225`); log (`:226-227`); `keurZet` (`:228-235`); `rondeStand` (`:236-243`) |
| `kantoor/toets-dashboardkeuze.mjs` | ja (`package.json:18`; geen eigen `toets:`-script gevonden) | Puur (`:10`); partner en agent, velden, rol (`:34-39`); kiezen, aanpassen, intrekken (`:40-48`); de telling met namen (`:49-56`); log (`:57`) |

Toetsen buiten de module die delen ervan raken: `releases/toets.mjs:10-91` (feedback en voortgang), `toets-offerte-uit-mail.mjs:182-187` (`dossierLijst`), `toets-offerteimport.mjs:169` (geen dossier bij een import), `portaal/toets.mjs:5`, `portaal/toets.mjs:23`, `portaal/toets.mjs:36` (sloten), `marketing/toets.mjs:52`, `urenapp/toets.mjs:119`, `achtergrond.mjs:381-389`, `voorstel-toets.mjs:8-9`.

## Wat de toetsen niet dekken, voor zover te zien

- `kantoor/feedback-werk.mjs` (maak en uitrol): geen toets gevonden.
- De opdrachtregel van `kantoor/feedback-claude.mjs` (`open`, `vandaag`, `uitvoeren`) als geheel: geen toets gevonden; wel `zet`, `keurZet`, `alleenOordeel` en `rondeStand`.
- De dagmelding over dossiers in `meldRonde` (KTH-12): geen toets gevonden in de gelezen koppen.
- De toets van het dossier rekent finance tot wie het dossier ziet (`kantoor/toets-dossier.mjs:177`); in productie haalt de server `tarief.lezen` bij iedereen behalve de eigenaar weg (`server.mjs:524`). De toets roept de route direct aan met eigen rechten en gaat buiten dat slot om.
- Dat de server de motor zonder push start (`push: null`): de toetsen geven een nep-push mee (`kantoor/toets-dossier.mjs:1-3`).
