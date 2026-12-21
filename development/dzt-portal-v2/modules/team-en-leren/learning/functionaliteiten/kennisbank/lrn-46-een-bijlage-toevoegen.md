# LRN-46 Een script of bestand toevoegen of een nieuwe versie zetten

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een collega zet een script of bestand bij een artikel, of een nieuwe versie van een bestaande bijlage. De server keurt het met een regel (geen AI) en noemt bij een fout het regelnummer, nooit de waarde. Weghalen bestaat niet; een nieuwe versie vervangt, de oude blijft.
- **Stand in v1:** achter `learning.kennis.bijlagen` (beginwaarde `false`, LRN-45) `[gecontroleerd]`.
- **Wie:** het team: niet het agent-account, met recht `werk.gebruiken` en niet de rollen stagiair, partner, klant, finance, marketing of agent (`learning/kennis.mjs:252`, `learning/kennis.mjs:476`). Ook `kennis_bijlage_toevoegen` in de team-MCP (`urenmcp/mcp.mjs:1336`, module Team-MCP).
- **Schermen:** onder een artikel, formulier Toevoegen en de knop Nieuwe versie (`learning.js:1195-1225`).
- **Routes, functie of taak:** `POST /api/learningkennisbijlage` (`learning/kennis.mjs:474-496`); `keurBijlage` (`learning/kennis.mjs:280-299`); `zonderKlantnaamBijlage` (`learning/kennis.mjs:302-308`).
- **Regels:**
  - Naam: letters, cijfers, punt, streep en spatie, hooguit 120 tekens, niet beginnend met punt of spatie, geen `..`; een naam die met `neryx-` begint geeft 403 (`learning/kennis.mjs:250`, `learning/kennis.mjs:281-282`).
  - Soorten: ps1, psm1, py, sh, sql, md, txt, json, csv, xml, pdf; 1 byte tot 2 MB; een PDF moet met `%PDF-` beginnen, een tekstbestand geldige UTF-8 zonder nul-byte (`learning/kennis.mjs:246-247`, `learning/kennis.mjs:283-291`).
  - Per regel: geen letterlijk wachtwoord of sleutel, geen echt IPv4-adres (documentatiebereik, loopback, 0.0.0.0 en netmaskers mogen), geen MAC-adres buiten leeg, broadcast en documentatie (`learning/kennis.mjs:254-298`).
  - Geen klantnaam in naam, versie of tekst, met het regelnummer (`learning/kennis.mjs:302-308`).
  - `vervangt` moet een bijlage van hetzelfde artikel zijn (`learning/kennis.mjs:487`).
  - Hooguit 30 per persoon per dag, geteld in `audit_event` onder een slot per persoon (`learning/kennis.mjs:248`, `learning/kennis.mjs:488-490`).
  - De sha256 wordt bewaard; audit `kennis.bijlage` met item, sha256, soort en vervangt (`learning/kennis.mjs:491-494`).
  - De server neemt hooguit 2,7 MB aan (`server.mjs:1621`).
- **Gegevens:** schrijft `kennis_bijlage`, `audit_event`; leest `kennis_item`, `klant`.
- **Toets:** `learning/toets.mjs:895`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/learningkennisbijlage'`, `keurBijlage`, `ipMag`, `bijlageSchrijver` | `learning/kennis.mjs:474`, `learning/kennis.mjs:280`, `learning/kennis.mjs:267`, `learning/kennis.mjs:252` |
| `GEHEIM`, `MAC`, `macMag` | `learning/kennis.mjs:255`, `learning/kennis.mjs:273`, `learning/kennis.mjs:274` |
