# Zoeken en inbox: toetsen

**Module:** [Zoeken en inbox](zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Van de toetsbestanden zijn de koppen van de blokken gelezen, niet elke bewering. De toetsen zijn niet uitgevoerd.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `zoek/toets.mjs` | ja (`package.json:18`); los `npm run toets:zoek` (`package.json:66`) | Puur: de zoekvraag (`zoek/toets.mjs:8-14`), de expressies van `DOC` tegen de migraties 1060 en 1356 (`15-17`), geen privémodules (`18-19`). Tegen het toets-cluster: prefix en groeperen (`79`), vertrouwelijk (`93`), meer woorden en nummers (`98`), filter op één module (`106`), treffers via de klant (`114`), klant en project met dezelfde naam (`121`), rechten van medewerker en stagiair (`127`, `152-169`), buiten Command (`131-143`), partner en marketing (`145`), accenten (`148`), mail zonder grant (`157`), Werk uit (`166`), de agent en de rem (`171-179`), snelheid met de indexen (`181-193`) |
| `inbox/toets.mjs` | ja (`package.json:18`); los `npm run toets:inbox` (`package.json:67`) | Triggers van 1080: ticket op naam (`36`), jezelf, oud item, inactief account (`58`), overdragen (`64`), opmerking met @naam (`71-84`), projecttaak en opmerking (`86`). De routes: eigen regels, gelezen, de agent (`95`), de stand in de regel (`102`), wegvegen (`112`), alles weg (`125`), `zonderGesprek` (`141`), 30 dagen (`152`). Modulebreed (1105): uren (`170-186`), Learning (`193-214`), nieuws (`216`), Wacht en geblokkeerd (`225-242`), fase over de streefdatum (`244`), geen inhoud in een regel (`255`). Migraties 1195 en 1201 heen en terug (`257-263`). `mensKop` uit `inbox.js` (`276`). Ook de triagemelding van Werk (`40-56`) |
| `eigentodo/toets.mjs` | ja (`package.json:18`) | Toevoegen en lezen van de eigen lijst (`23`), privé voor een ander, finance en de agent (`30-34`), keuren (`36`), afvinken, terugzetten en wijzigen (`41`), naar een project: alleen het team, de todo weg, de audit zonder tekst, een afgerond project niet (`57-71`). Ook de migratie 1129 (het project Shelf, van Werk) (`48`) |

Toetsen van andere modules die deze routes raken, alleen op de regel gelezen: `klantportaal/toets.mjs:95` en `256`, `werk/toets-partner.mjs:16` en `183`, `marketing/toets.mjs:54` en `96`, `kantoorscherm/toets.mjs:129` (deze rollen krijgen de routes niet), `portaal/toets.mjs:4-5` (de paden op het portaal), `werk/toets-a.mjs:150-152` en `mail/toets.mjs:3617` (zoeken in mail).

## Wat de toetsen niet dekken, voor zover te zien

- De schermen: `zoek/scherm.js` en `inbox/inbox.js` hebben geen toets, behalve `mensKop` (`inbox/toets.mjs:276-285`). Dus niet: de teller, het venster, Berichten en de filters, openen in de juiste module, vegen, Reageer, Akkoord op een post, Wat is er nieuw, de titel voor Werkvelden.
- Het paneel Mijn todo's op Home.
- De grens van 200 open todo's en het slot per persoon: geen blok met die naam in `eigentodo/toets.mjs` `[onbekend]`.
- Het weghalen van een eigen todo: alleen dat een ander het niet kan (`eigentodo/toets.mjs:32`).
- De lijst van hooguit 50 plus 50 regels in `GET /api/inbox`: geen blok met die naam `[onbekend]`.
- De grens van 100 tekens en de onbekende module bij zoeken: geen blok met die naam `[onbekend]`.
- De meldingen die andere modules maken (chat, escalatie, feedback en de rest) staan in de toetsen van die modules, niet hier.
