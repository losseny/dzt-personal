# Uren-MCP: gegevens

**Module:** [Uren-MCP](uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft één eigen tabel (`mcp_limiet`). De andere tabellen leest of schrijft zij met eigen SQL naast de routes die zij aanroept. Wat die routes zelf lezen en schrijven, staat bij hun eigen module.

| Tabel | Wat erin staat | Gemaakt in | Gelezen of geschreven door deze module |
|---|---|---|---|
| `mcp_limiet` | Per gebruiker een eigen waarde voor `totaal`, `taak_aanmaken`, `taak_bijwerken`, `ticket_maken`, `offerte_opstellen` en `per_aanroep`, met `door`, `gewijzigd` en `row_version` | `migraties/1190-mcp-limieten.sql:5-16` | Gelezen in `urenmcp/limieten.mjs:14` en `urenmcp/limieten.mjs:25`; geschreven in `urenmcp/limieten.mjs:39-47` |
| `feature_flag` | De elf schakelaars van de koppeling | `006-koppelingen-en-flags.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:422` en via `vlag` in `urenmcp/mcp.mjs:124`, `urenmcp/mcp.mjs:129`, `urenmcp/mcp.mjs:131`, `urenmcp/mcp.mjs:194` |
| `audit_event` | Eén regel per schrijfactie | `004-audit-en-idempotentie.sql` (volgens de inventaris) | Geteld in `urenmcp/mcp.mjs:147`, `urenmcp/mcp.mjs:218`, `urenmcp/mcp.mjs:453`, `urenmcp/mcp.mjs:626`; geschreven via `audit` in `urenmcp/mcp.mjs:223`, `urenmcp/mcp.mjs:365`, `urenmcp/mcp.mjs:390`, `urenmcp/mcp.mjs:414` en `urenmcp/limieten.mjs:49` |
| `command_receipt` | De sleutel, de gebruiker, de hash van het verzoek en het antwoord van een schrijfactie met `opdracht_id` | `004-audit-en-idempotentie.sql` (volgens de inventaris) | Gelezen en geschreven in `urenmcp/mcp.mjs:209-224` |
| `uur` | De uren | `001-basis.sql` (volgens de inventaris); `bron` mag `claude` zijn sinds `migraties/1111-uren-mcp.sql:4-5` | Gelezen in `urenmcp/mcp.mjs:159`, `urenmcp/mcp.mjs:165`, `urenmcp/mcp.mjs:359`, `urenmcp/mcp.mjs:384`, `urenmcp/mcp.mjs:408`; alleen de kolom `bron` geschreven in `urenmcp/mcp.mjs:364` en `urenmcp/mcp.mjs:389` |
| `rit` | De ritten | `016-ritten.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:392` en `urenmcp/mcp.mjs:409` |
| `project`, `klant` | Stamgegevens | `001-basis.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:156`, `urenmcp/mcp.mjs:384`, `urenmcp/mcp.mjs:456`, `urenmcp/mcp.mjs:618`, `urenmcp/mcp.mjs:630` |
| `werkitem` | Tickets en dev-items | `1020-werk.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:350`, `urenmcp/mcp.mjs:594`, `urenmcp/mcp.mjs:606`, `urenmcp/mcp.mjs:678` |
| `projectstap` | Projecttaken | `1046-projectsoort.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:556`, `urenmcp/mcp.mjs:847`, `urenmcp/mcp.mjs:853`, `urenmcp/mcp.mjs:882` |
| `projectfase` | Fases van een project | `1020-werk.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:728` en `urenmcp/mcp.mjs:734` |
| `projectdoc`, `projectdoc_punt` | Apparaten en plekken in de documentatie van een project | `1138-projectdoc.sql`, `1420-projectdoc-punten.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:782` en `urenmcp/mcp.mjs:774` |
| `klant_contact` | Contactpersonen van een klant | `1283-klantprofiel-en-contacten.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:679-681` |
| `factuur`, `factuur_regel` | Facturen en hun regels | `011-facturen.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:630-632` |
| `offerte` | Offertes | `001-basis.sql` (volgens de inventaris) | Gelezen in `urenmcp/mcp.mjs:1010` |
| `gebruiker` | Accounts | `001-basis.sql` (volgens de inventaris) | Gelezen in `urenmcp/limieten.mjs:24` en `urenmcp/limieten.mjs:31`; via de query `TEAM` van `werk/routes.mjs` in `urenmcp/mcp.mjs:840` en `urenmcp/mcp.mjs:873` |

De migraties met "volgens de inventaris" komen uit [inventaris/tabellen/tabellen.md](../../../inventaris/tabellen/tabellen.md) en zijn hier niet geopend.

## Eenheden en vaste afspraken

- **Minuten.** Een uur is 1 tot 1440 hele minuten (`urenmcp/mcp.mjs:90`, `urenmcp/mcp.mjs:153`); het dagtotaal is hooguit 1440 (`urenmcp/mcp.mjs:161`).
- **Kilometers.** De tool neemt kilometers als getal met één decimaal; naar de route en in de tabel `rit` zijn het hectometers (`km_hm`) (`urenmcp/mcp.mjs:388`, `urenmcp/mcp.mjs:392-393`).
- **Centen.** Bedragen in een offerte of factuurconcept gaan als tekst in hele centen (`urenmcp/mcp.mjs:1110`, `urenmcp/mcp.mjs:1463`).
- **Datums.** `JJJJ-MM-DD`; het schema eist een jaar dat met 20 begint (`urenmcp/mcp.mjs:1064`). Een week is de datum van de maandag (`urenmcp/mcp.mjs:325`).
- **De dag van een limiet.** Een dag begint om middernacht in Europe/Amsterdam (`urenmcp/mcp.mjs:148`, `urenmcp/mcp.mjs:219`).
- **Herkomst van een uur.** `uur.bron = 'claude'` voor elk uur en reisuur dat via de koppeling is geschreven (`urenmcp/mcp.mjs:364`, `urenmcp/mcp.mjs:389`); alleen zulke uren kan de koppeling wijzigen (`urenmcp/mcp.mjs:166`).
- **Sleutels.** Een ticket of projecttaak heeft een sleutel van twee tot vijf hoofdletters, een streepje en cijfers (`urenmcp/mcp.mjs:232`). Een kennisartikel heeft een id van 32 hexadecimale tekens (`urenmcp/mcp.mjs:1300`).
- **Hash van een verzoek.** SHA-256 over `mcp.<actie>` en de inhoud als JSON (`urenmcp/mcp.mjs:207`).
