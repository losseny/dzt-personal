# LRN-43 Aanpassen met de AI

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een artikel geeft een collega een aanvulling als tekst, een PDF en of hooguit vijf foto's. Het model werkt de procedure bij: de nieuwste informatie wint, de rest blijft staan, een foto komt onder de stap die hij laat zien. De code keurt de uitkomst en bewaart hem meteen, met een regel in de versiegeschiedenis.
- **Stand in v1:** achter `learning` en `learning.kennis` (`learning/kennis-aanpassen.mjs:141`) `[gecontroleerd]`.
- **Wie:** iedereen behalve het agent-account (`learning/kennis-aanpassen.mjs:141`). Ook `kennis_aanpassen` in de team-MCP gebruikt deze route (`urenmcp/mcp.mjs:1308`, module Team-MCP).
- **Schermen:** onder een artikel, Aanpassen (`learning.js:1274-1309`).
- **Routes, functie of taak:** `POST /api/learningkennisaanpassen` (`learning/kennis-aanpassen.mjs:143-205`); `aanpasPrompt`, `keurAanpassing`, `kernVan`, `metVersieregel`, `vraagMetBeelden` (`learning/kennis-aanpassen.mjs:33-129`).
- **Regels:**
  - Tekst hooguit 20000 tekens, PDF hooguit 8 MB, hooguit vijf foto's van 5 MB (png, jpeg, gif of webp, gecontroleerd op de eerste bytes); minstens tien tekens tekst of een PDF of foto (`learning/kennis-aanpassen.mjs:25-29`, `learning/kennis-aanpassen.mjs:132-152`).
  - Hooguit tien per persoon per dag, geteld in `audit_event` met `kennis.aanpassen` en `kennis.aanpassen.mislukt` (`learning/kennis-aanpassen.mjs:153-154`).
  - Een procedure langer dan 30000 tekens geeft 409: gebruik Bewerken (`learning/kennis-aanpassen.mjs:157`).
  - Een PDF wordt gelezen met `leesBoek` uit Groei; zonder leesbare tekst 422 (`learning/kennis-aanpassen.mjs:159-164`).
  - Met foto's gaat de prompt met de foto's naar de CLI met stream-json; anders naar het tekstmodel (`learning/kennis-aanpassen.mjs:99-129`, `learning/kennis-aanpassen.mjs:167`). Het privacyfilter gaat alleen over de tekst (`learning/kennis-aanpassen.mjs:97`, `learning/kennis-aanpassen.mjs:104`).
  - Keuring: niet korter dan 80 tekens, niet langer dan 30000, niet minder dan de helft van een tekst van meer dan 400 tekens, geen inleiding; elk commando, IP-adres, getal met eenheid en elke "let op"-regel uit de oude tekst moet terugkomen, tenzij de collega de oude waarde in zijn aanvulling noemt (`learning/kennis-aanpassen.mjs:53-85`). Twee pogingen (`learning/kennis-aanpassen.mjs:169-172`).
  - Een verdwenen stap geeft 422, een andere mislukking 503; een mislukking komt buiten de transactie in de audit (`learning/kennis-aanpassen.mjs:173-175`).
  - Een gebruikte foto komt één keer in `kennis_beeld`; een onbekende beeldregel valt weg (`learning/kennis-aanpassen.mjs:178-197`).
  - Status als bij Bewerken; audit `kennis.aanpassen`; een regel in `learning.nieuws` (`learning/kennis-aanpassen.mjs:199-203`).
  - De schil stuurt een Idempotency-Key uit de hash van de invoer: opnieuw klikken geeft het eerste antwoord (`learning.js:1297-1299`). De server neemt hooguit 20 MB aan (`server.mjs:1621`).
- **Gegevens:** leest en schrijft `kennis_item`, `kennis_beeld`, `kennis_versie`, `learning.nieuws`, `audit_event`.
- **Toets:** `learning/toets-aanpassen.mjs` (zonder database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakAanpasRoutes`, `'POST /api/learningkennisaanpassen'` | `learning/kennis-aanpassen.mjs:140`, `learning/kennis-aanpassen.mjs:143` |
| `aanpasPrompt`, `keurAanpassing`, `kernVan`, `metVersieregel` | `learning/kennis-aanpassen.mjs:33`, `learning/kennis-aanpassen.mjs:74`, `learning/kennis-aanpassen.mjs:60`, `learning/kennis-aanpassen.mjs:88` |
| `vraagMetBeelden`, `fotoVan`, `beeldType` | `learning/kennis-aanpassen.mjs:99`, `learning/kennis-aanpassen.mjs:132`, `learning/kennis-aanpassen.mjs:28` |
| `aanpasBlok` | `learning.js:1274` |
