# LRN-45 Scripts en bestanden bij een artikel lezen en downloaden

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder een artikel de lijst van scripts en bestanden met versie, grootte, wanneer en door wie, met Oudere versie of Vervallen erbij. Een tik downloadt het bestand; een PDF opent in een nieuw tabblad.
- **Stand in v1:** achter `learning`, `learning.kennis` en `learning.kennis.bijlagen` (beginwaarde `false`, `migraties/1415-kennis-bijlagen.sql:21-23`; `learning/kennis.mjs:358`) `[gecontroleerd]`.
- **Wie:** wie de kennisbank leest (`learning/kennis.mjs:456`).
- **Schermen:** onder een artikel, blok Scripts en bestanden (`learning.js:1188-1230`); met de flag uit verdwijnt het blok (`learning.js:1193`).
- **Routes, functie of taak:** `GET /api/learningkennisbijlagen?id=<artikel>` (`learning/kennis.mjs:457-463`); `GET /api/learningkennisbijlage?b=<id>` (`learning/kennis.mjs:464-473`).
- **Regels:** de lijst geeft ook of de gebruiker mag toevoegen en of hij mag laten vervallen (`learning/kennis.mjs:462`). Een vervallen bijlage blijft te downloaden (`learning.js:1222`, `learning/kennis.mjs:243`). Een tekstbestand gaat als bijlage met een veilige naam; een PDF zonder die kop (`learning/kennis.mjs:470-472`). Niet in de cache van de browser (`learning/kennis.mjs:471`).
- **Gegevens:** leest `kennis_bijlage`, `gebruiker`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learningkennisbijlagen'`, `'GET /api/learningkennisbijlage'`, `BIJLAGE_LIJST` | `learning/kennis.mjs:457`, `learning/kennis.mjs:464`, `learning/kennis.mjs:310` |
| `bijlagenBlok` | `learning.js:1188` |
