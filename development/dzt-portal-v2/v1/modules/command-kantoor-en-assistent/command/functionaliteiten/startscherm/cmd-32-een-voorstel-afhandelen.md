# CMD-32 Een voorstel afhandelen

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de knoppen op een voorstel: Later of Herinner me (rust tot een dag), Laten liggen (alleen vandaag), Al opgepakt of Klaar (de
  veeg, na 5 s zonder Ongedaan), Concept klaarzetten (een AI-concept in Gmail), een werkwoord van Chief (Ja via het Kantoor), of Naar een
  collega.
- **Stand in v1:** aan. Een getypt of gezegd ja, nee, later of al opgepakt (`vang`, `app.js:7386-7404`) werkt alleen via het gesprek, dat
  uit beeld is (`GEEN_CHAT`).
- **Wie:** de gebruiker van het startscherm.
- **Schermen:** de kaarten op `#vandaag`.
- **Routes, functie of taak:** `doe` (`app.js:7418-7510`). `POST /api/open` met `rust`, `tot` of `rustUit` (module vandaag-en-dag,
  `app.js:7423`, `app.js:7427`); `POST /api/v1/threads/:id/ai-draft` en `GET /api/v1/threads/:id` (module mail-weging-en-concepten,
  `app.js:7453`, `app.js:7460`); `zaakKlaar` (`app.js:7806`); `POST /api/kantoor` (module kantoor-motor, `app.js:7487`, `app.js:7495`). De functies in `jedag.js` horen sinds het besluit van Losseny van 21 december 2026 bij de module vandaag-en-dag; daar staan ze beschreven in [VND-61](../../../vandaag-en-dag/functionaliteiten/jedag/vnd-61-voorstellen-uit-open-voor-het-startscherm.md). Deze functionaliteit beschrijft wat Command ermee doet.
- **Regels:**
  - Later: rust tot de eerstvolgende maandag; Herinner me: morgen (alleen op een werkdag), maandag, volgende week of een eigen datum tot
    366 dagen vooruit; elk met Ongedaan; in Gmail en Notion verandert niets (`app.js:7420-7431`, `jedag.js:156-163`, `app.js:7003-7011`).
  - Laten liggen: alleen vandaag op dit toestel (`app.js:7437-7441`).
  - Concept klaarzetten: daarna elke 4 s kijken, hooguit 30 keer; is het budget op, dan een vaste zin (`app.js:7444-7465`, `app.js:5475`).
  - De veeg gaat met de versie die op de kaart stond; staat de rij niet meer op Open, dan een melding (`app.js:7466-7478`).
  - Een werkwoord: eerst een voorstel bij Chief, dan meteen Ja (`doe`); de id wordt meteen bewaard, zodat een tweede tik niet een tweede
    voorstel maakt; 409 telt als al gezegd (`app.js:7484-7505`).
  - Naar een collega die eerst een taak moet invullen, gaat via het gesprek met Aanpassen (`app.js:7432-7436`).
  - Na afhandelen klapt de kaart in met een zin en eventueel Ongedaan; er komen nooit meer dan drie open (`app.js:7406-7417`).
- **Gegevens:** `localStorage` `dzt-home-<dag>` (`weg`, `chat`).
- **Toets:** `vandaag/toets-moment.mjs:189-191` (onder meer `herinnerDagen`).
- **Zekerheid:** `[gecontroleerd]` voor de pagina; wat de routes op de server doen hoort bij de genoemde modules.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herinnerMenu` | `app.js:7003-7011` |
| `vang`, `klap`, `herstel`, `doe` | `app.js:7386-7510` |
| `herinnerDagen` | `jedag.js:156-163` |
