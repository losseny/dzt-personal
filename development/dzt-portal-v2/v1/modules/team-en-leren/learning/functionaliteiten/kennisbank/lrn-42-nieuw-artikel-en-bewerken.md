# LRN-42 Nieuw artikel en Bewerken

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega schrijft zelf een nieuw artikel of bewerkt een bestaand, zonder AI. Elke wijziging bewaart eerst de vorige stand. Een nieuw artikel staat op Ongetest tot iemand "getest in het veld" aanvinkt; een gewijzigde tekst van een geverifieerd artikel wordt weer Ongetest.
- **Stand in v1:** achter `learning` en `learning.kennis` `[gecontroleerd]`.
- **Wie:** iedereen behalve het agent-account (`learning/kennis.mjs:357`, `learning/kennis.mjs:378-380`). Ook `kennis_schrijven` in de team-MCP gebruikt deze route (`learning/kennis.mjs:9`; module Team-MCP).
- **Schermen:** knop Nieuw artikel in `#kennis`; Bewerken onder een artikel (`learning.js:1155`, `learning.js:1182`, `learning.js:1234-1271`).
- **Routes, functie of taak:** `POST /api/learningkennisschrijf` (`learning/kennis.mjs:379-395`); `keurArtikel` (`learning/kennis.mjs:176-191`); `bewaarKennis` (`learning/kennis.mjs:203-240`).
- **Regels:**
  - Velden met grenzen: titel 1 tot 300, component 80, symptoom en oplossing 4000, versie 200, inhoud 60000 tekens; soort uit een vaste lijst van tien; `kb_link` alleen `https://` (`learning/kennis.mjs:170-186`).
  - Geen klantnaam in het artikel; de server weigert met 400 (`learning/kennis.mjs:194-196`, `learning/kennis.mjs:387`).
  - Hooguit 30 per persoon per dag, geteld in `audit_event` (`learning/kennis.mjs:172`, `learning/kennis.mjs:388-389`).
  - Een titel mag maar één keer voorkomen (zonder hoofdletters), onder een slot per titel (`learning/kennis.mjs:204-205`, `learning/kennis.mjs:213-228`).
  - Een Beslisboom moet door de keuring van Vraag DZT (`learning/kennis.mjs:206-211`). Een regel van Vraag DZT die verandert, gaat terug in de schaduw (`regel_aan = false`, `learning/kennis.mjs:232-233`).
  - Status: nieuw is Ongetest, met `getest` Geverifieerd (DZT); een tekstwijziging van een geverifieerd artikel zonder `getest` wordt Ongetest (`learning/kennis.mjs:199-201`, `learning/kennis.mjs:216`, `learning/kennis.mjs:234`).
  - De vorige stand gaat naar `kennis_versie` (`learning/kennis.mjs:235-236`).
  - Audit `kennis.schrijven` met id, nieuw en getest; een regel in `learning.nieuws` "Nieuw: ..." of "Bijgewerkt: ..." met een link (`learning/kennis.mjs:391-393`).
  - De server neemt hooguit 300 kB aan (`server.mjs:1621`).
- **Gegevens:** schrijft `kennis_item`, `kennis_versie`, `learning.nieuws`, `audit_event`; leest `klant`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/learningkennisschrijf'`, `keurArtikel`, `bewaarKennis`, `zonderKlantnaam` | `learning/kennis.mjs:379`, `learning/kennis.mjs:176`, `learning/kennis.mjs:203`, `learning/kennis.mjs:194` |
| `SOORTEN`, `STATUSSEN`, `KENNIS_SCHRIJF_PER_DAG` | `learning/kennis.mjs:170`, `learning/kennis.mjs:171`, `learning/kennis.mjs:172` |
| `artikelForm` | `learning.js:1234` |
