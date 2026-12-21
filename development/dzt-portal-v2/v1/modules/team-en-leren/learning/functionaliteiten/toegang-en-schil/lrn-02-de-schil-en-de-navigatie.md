# LRN-02 De schil en de navigatie

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de pagina van Learning: laden, kiezen welk scherm bij het adres hoort, de tabbalk, het menu en de zijbalk, Terug, de link Naar Command en de link Mijn uren.
- **Stand in v1:** aan zodra de flag `learning` aan staat (zie LRN-01). Zonder leerroute maar met de kennisbank opent alleen de kennisbank (`learning.js:188-190`) `[gecontroleerd]`.
- **Wie:** iedereen die door de poort komt; de inhoud volgt de rol (LRN-01).
- **Schermen:** `learning.html` met `learning.js`; schermen op het hash-pad: begin (`#`), `#stuk/<id>`, `#week0/<id>`, `#extra/<id>`, `#stage[/<code>]`, `#keur/<opdracht>/<gebruiker>`, `#overzicht`, `#als/<id>[/...]`, `#kennis[/<id>]`, `#ceo[/<id>]`, `#ceoboekje`, `#ceoboeken` (`learning.js:220-247`).
- **Routes, functie of taak:** `GET /api/ik` en `GET /api/learning` bij het laden (`learning.js:184-198`); `GET /api/learningceo` voor de eigenaar (`learning.js:187`). Functies `laad`, `toon`, `tekenNav`, `schermen`, `naarCommand`, `urenAdres`.
- **Regels:**
  - De menu-items: Begin en Kennisbank; Team alleen naast een eigen route of de CEO-route als er stagiairs of losse opdrachten zijn om te keuren; Uren alleen met een eigen route; zonder route alleen Kennisbank (`learning.js:340-345`).
  - Naar Command staat er op een eigen adres alleen als de server `command` meegeeft (eigenaar, niet de agent; `learning/routes.mjs:261`, `learning.js:31-35`). De doelen staan hard in de code (`learning.js:34`).
  - Mijn uren gaat per host naar een ander adres (`learning.js:208`).
  - Terug gaat naar de vorige plek met de scrollstand (`learning.js:209-218`).
  - Weghalen (dagplan, eigen boek) gaat na 10 seconden, met Ongedaan; bij het verlaten van de pagina gaat het meteen (`learning.js:51-67`).
  - Vragen gaan via een eigen venster, niet via een browservraag (`learning.js:40-47`). Uitzondering: Vervallen bij een bijlage gebruikt `confirm` (`learning.js:1222`).
  - Een handeling via `doe` wordt geweigerd tijdens meekijken (`learning.js:199-202`).
- **Gegevens:** geen eigen opslag; `localStorage` voor de uitleg (`learning-uitleg`), de gevierde mijlpalen (`learning-behaald`, `learning-ceo-behaald`) en de laatste export (`dzt-kennis-export`) (`learning.js:299`, `learning.js:491`, `learning.js:868`, `learning.js:1052`).
- **Toets:** `learning/toets.mjs:872` (de host-schil); geen toets van het scherm zelf gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laad`, `toon`, `doe` | `learning.js:184`, `learning.js:220`, `learning.js:199` |
| `schermen`, `tekenNav`, `zetWie` | `learning.js:340`, `learning.js:347`, `learning.js:356` |
| `naarCommand`, `urenAdres`, `weghalen`, `vraag` | `learning.js:31`, `learning.js:208`, `learning.js:52`, `learning.js:40` |
| De pagina | `learning.html:121-135` |
