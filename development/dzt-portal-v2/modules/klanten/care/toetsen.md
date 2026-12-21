# Care: toetsen

**Module:** [Care](care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `care/toets.mjs` | ja (`package.json:18`); los met `npm run toets:carereis` (`package.json:156`) | De kalender en de inhaalgrens (`care/toets.mjs:9`, `:25`); de onboarding (`:28`); de ronde in de schaduw (`:99`), zonder adres, mailbox of Werk (`:106`), met voorstel en ticket (`:113`); Open (`:139`); de route en afvinken (`:147`); de velden van de reis na een factuur (`:167`); aanpassen maakt de opmaak leeg (`:177`); achter de schermen per maand en in het Engels (`:186`); geen onboarding voor een oud contract (`:199`) |
| `care/toets-rapport.mjs` | ja (`package.json:18`); los met `npm run toets:carerapport` (`package.json:157`) | Periodes per maand (`:12`); eigen regelwerk (`:28`); de vaste mails (`:43`, `:48`); de poort (`:55`); de PDF (`:68`); de tekst van het model (`:74`); democlant en nieuw contract (`:103`); de gegevens (`:113`); de tekstronde (`:149`); de techneut als stagiair (`:158`); wie erbij mag (`:166`); bewerken (`:178`); een andere klantnaam (`:187`); goedkeuren (`:193-199`); Verstuur (`:204`); de welkomstmail (`:218`); vanzelf versturen (`:243`, `:252`); zelf maken en het contract (`:254`); per maand (`:263`); na de proef (`:285`) |
| `toets.mjs` | ja (`package.json:18`) | Het Care-contract: rechten, start, Care-uren buiten het urenvoorstel, voorstel, wijzigen na factuur, annuleren, overstap (`toets.mjs:836-880`); de bundel na de overstap, inbegrepen uren, start na gefactureerde uren en overlap (`toets.mjs:2960-2974`) |

Ook `werk/toets-geencontract.mjs`, `werk/toets-escalatie.mjs`, `werk/toets-b.mjs`, `klantportaal/toets.mjs`, `regels/toets.mjs`, `klanten/toets.mjs`, `orders/toets.mjs` en `beveiliging/toets.mjs` noemen Care-tabellen; die horen bij hun eigen module en zijn niet gelezen.

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: de schermen in een browser (`care/rapport-scherm.js`, de sectie in `sales/schermen.js`, het doorloopmenu in `portaal/portaal.js`, het blok op de klantkaart in `app.js`), heropenen (CAR-27), `GET /api/carestart/:id` met `uitOfferte` (CAR-04) en het contract bij akkoord (CAR-03). De toetsbestanden zijn niet regel voor regel gelezen; wat een blok precies beweert, is `[onbekend]`.
