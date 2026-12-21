# Facturen: toetsen

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Gelezen: de kopregels van de blokken en de regels die op de routes van deze module zoeken. Niet elke bewering is nagelezen.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | Blok "Module 6: facturen" (`toets.mjs:578-749`): open regels en de grens van de overstap (`toets.mjs:582-595`), twee voorstellen tegelijk (FAC-01, `toets.mjs:596`), vrije regel aanpassen (`toets.mjs:614`), klantgegevens vanaf de factuur (`toets.mjs:625-634`), voorbeeld-PDF en pro forma (`toets.mjs:636-640`), uitgeven met bedrijfs- en klantgegevens (`toets.mjs:641-659`), de reeks op Harvest (`toets.mjs:660`), het Harvest-archief (`toets.mjs:663-679`), lijkt dubbel en de waarschuwingen (`toets.mjs:680-728`), onveranderlijk (`toets.mjs:729`), overdracht en export (`toets.mjs:735`), betaling (`toets.mjs:740-749`); verder de bankkoppeling (`toets.mjs:750-815`, module Bank), tweede factuur en vaste prijs (`toets.mjs:816`), creditnota FAC-05 (`toets.mjs:824`), Care (`toets.mjs:836-886`), een echte PDF met Chrome (`toets.mjs:888-891`), factuurtaal (`toets.mjs:893-901`), mail- en pro-formaconcept (`toets.mjs:1906-1947`), geldfixes (`toets.mjs:2889-2960`) |
| `geld.mjs --toets` | ja (`package.json:18`) | Invoer lezen, weergave, `centUit`, optellen en btw (`geld.mjs:65-92`) |
| `sales/toets.mjs` | ja (zie `inventaris/toetsen.md`) | De pure regels van het overzicht en een paar routes van het scherm (`sales/toets.mjs:69-73`); welke precies is niet nagelezen |
| `po/toets-voorstel.mjs` | ja | Factuurvoorstellen uit een PO, ook 403 voor een medewerker (`po/toets-voorstel.mjs:65-71`) |
| `urenmcp/toets.mjs` | ja | Concept en pro forma via Claude (`urenmcp/toets.mjs:754`) |
| `portaal/toets.mjs` | ja | De factuurroutes zijn op het portaal alleen van de eigenaar (`portaal/toets.mjs:12`, `portaal/toets.mjs:28-29`) |
| `orders/toets.mjs` | ja | Finance leest `/api/facturen` ook in Command niet meer; de factuurroutes voor anderen dan de eigenaar (`orders/toets.mjs:314`, `orders/toets.mjs:329-330`) |
| `eigenaarslot/toets.mjs` | ja | Het tweede slot van de eigenaar op de factuurroutes (`eigenaarslot/toets.mjs:62`, `eigenaarslot/toets.mjs:121`, `eigenaarslot/toets.mjs:131`) |
| `vandaag/toets.mjs` | ja | De ochtendbriefing met facturen en uren die nog niet goedgekeurd zijn (`vandaag/toets.mjs:755`, `vandaag/toets.mjs:879`) |
| `sectie/toets.mjs` | ja | De sectie leest facturen alleen voor de eigenaar (`sectie/toets.mjs:22-23`, `sectie/toets.mjs:84`) |
| `learning/toets.mjs` | ja | Een stagiair komt niet bij `/api/facturen` (`learning/toets.mjs:242`) |
| `toets-offerteimport.mjs` | ja | Een factuur uit een geïmporteerde offerte (`toets-offerteimport.mjs:257`, `toets-offerteimport.mjs:260`) |
| `kantoor/toets.mjs` | ja | `conceptFacturen` en `openstaandeFacturen` (gevonden op de namen; niet nagelezen) |
| `huisstijl/toets.mjs` | ja | Gebruikt `maakPdf` uit `factuur_pdf.mjs` (`huisstijl/toets.mjs:19`) |

"In de keten" komt uit [inventaris/toetsen.md](../../../inventaris/toetsen.md); voor `toets.mjs` en `geld.mjs` ook gezien in `package.json:18`.

## Wat de toetsen niet dekken, voor zover te zien

- `POST /api/povoorstellen/:id/ja` en `/nee` zijn alleen in `po/toets-voorstel.mjs` gezocht; of beide paden daar worden doorlopen is niet nagelezen `[onbekend]`.
- Geen toets gevonden voor het scherm Factuur versturen (FAC-24) en voor `controleerFactuurMails` als taak (alleen de route `mailcontrole`, `toets.mjs:1938`).
- Geen toets gevonden op de naam `ibanGeldig`; de IBAN-controle wordt wel geraakt via `PUT /api/instellingen` (`toets.mjs:644`).
- Geen toets gevonden op de naam `urenNietGoedgekeurd` in `toets.mjs`; wel de uitkomst in `vandaag/toets.mjs:755`.
- `toets.mjs` geeft de route een eigen grens `urenVanaf: '2026-01-01'` (`toets.mjs:203-204`); de echte grens wordt apart getoetst (`toets.mjs:587`).
