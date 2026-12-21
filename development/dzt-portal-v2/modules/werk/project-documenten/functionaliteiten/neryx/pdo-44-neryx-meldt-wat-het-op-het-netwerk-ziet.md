# PDO-44 Neryx meldt wat het op het netwerk ziet

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een box stuurt een lijst van apparaten die hij zag. Een bekend apparaat krijgt alleen IP, MAC, firmware en model bijgewerkt, met de vorige waarden in de geschiedenis; een onbekend apparaat wordt een voorstel; twijfel wordt vastgelegd zonder te schrijven.
- **Stand in v1:** achter de vlag `neryx.doc` (de route) en `neryx.doc.schrijven` (schrijven); beide beginnen uit. Met `neryx.doc.schrijven` uit is het schaduw: alleen vastleggen wat het zou doen (`neryx/doc.mjs:16`, `neryx/doc.mjs:96-97`, `neryx/doc.mjs:116`, `migraties/1425-neryx-documentatie.sql:40-43`). `[gecontroleerd]`.
- **Wie:** een box met een geldige sleutel (PDO-43). In de audit zonder actor (`neryx/doc.mjs:19`, `neryx/doc.mjs:122`).
- **Schermen:** geen scherm voor de box; de voorstellen in PDO-45; "Gezien door Neryx" in het profiel (`werk/scherm.js:3109`).
- **Routes, functie of taak:** `POST /api/neryx/waarneming` met `{ apparaten: [...] }` (`server.mjs:1480`, `neryx/doc.mjs:94-127`); `keurItem`, `passend`, `wijziging` (`neryx/doc.mjs:31-65`).
- **Regels:** hooguit `MAX_ITEMS` (500) per verzoek (`neryx/doc.mjs:17`, `neryx/doc.mjs:95`); het verzoek hooguit 512 KB en met CSRF-controle (`server.mjs:1480`). Elk item: IP moet `net.isIP` doorstaan, MAC een gewone schrijfwijze, firmware en model een vaste tekenset en lengte; één fout item geeft 400 en er wordt niets geschreven (`neryx/doc.mjs:25-43`). Zonder MAC en zonder serie van minstens 4 tekens wordt een item overgeslagen (`neryx/doc.mjs:41`). Herkennen op MAC, ook een MAC in het veld serie, of op serienummer (`neryx/doc.mjs:46-55`). Twee of meer passen: `twijfel`; geen: `nieuw`; één: alleen de velden die anders zijn; een model telt pas als ander model als de sleutel van PDO-19 verschilt (`neryx/doc.mjs:58-65`, `neryx/doc.mjs:109-113`). Een open waarneming per box, soort en sleutel wordt bijgewerkt in plaats van verdubbeld (`neryx/doc.mjs:103-105`, `migraties/1425-neryx-documentatie.sql:35`). Bij schrijven: een rij in `projectdoc_versie` met bron `neryx`, de velden en `gezien` bijgewerkt, `row_version` omhoog, audit `neryx.bijgewerkt` (`neryx/doc.mjs:117-122`). Nooit status, plek, notitie, login of weghalen (`neryx/doc.mjs:8`). Alles in één transactie met `FOR UPDATE` op de apparaten (`neryx/doc.mjs:98-102`, `neryx/doc.mjs:124-125`).
- **Gegevens:** schrijft `neryx_waarneming`, `projectdoc`, `projectdoc_versie`, `audit_event`.
- **Toets:** `werk/toets-projectdoc.mjs:604`, `werk/toets-projectdoc.mjs:610`, `werk/toets-projectdoc.mjs:638-652`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurItem`, `passend`, `wijziging`, `waarneming` | `neryx/doc.mjs:31`, `neryx/doc.mjs:46`, `neryx/doc.mjs:58`, `neryx/doc.mjs:94` |
