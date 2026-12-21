# Kansen: toetsen

**Module:** [Kansen](kansen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `salesapp/toets.mjs` | ja (`package.json:18`) | De volgende actie uit het scherm (los gedraaid); de kern (stand, pijplijn, Klaar zonder privé, Vandaag met geld eerst, `zonderBron`, bord, forecast, `keurVeld`, `kansVan`); de voorgestelde stap; prompt en keuring van het AI-voorstel; nul Notion-aanroepen; het Sales-adres, de schakelaar, wie mag, `sales.gebruiken`, het portaal, kansen lezen op het portaal, de links, 409 en de fase zonder de schakelaar van Opvolgen, Access (`salesapp/toets.mjs:12-266`) |
| `salesdb/toets.mjs` | ja | De import: kern (klant, dossier, rij, actie, besluit) en tegen een wegwerp-cluster: bijwerken, proefrun, idempotent, DZT wint, terugdraaien bij een fout, unieke sleutels (`salesdb/toets.mjs:7-147`) |
| `salesdb/toets-kansen.mjs` | ja | Acceptatieproeven A tot en met E en G via de echte server: zonder project en waarde, versie en rechten, contactmoment tegenover een veld, fase en actie overal gelijk (ook via het bord en Opvolgen), eindklant en partner, dubbele import, twijfelgeval, werken zonder Notion (`salesdb/toets-kansen.mjs:41-152`) |
| `opvolgen/toets.mjs` | ja | Kern (deal, stil, mailcontact, keurActie, adres, taal, onderwerp, tekst) en de routes tegen een wegwerp-cluster: offerte per kans, status, volgende stap, opvolgconcept (`opvolgen/toets.mjs:15-150`) |
| `acquisitie/toets.mjs` | ja | Score, wachtrij, reis (puur) en de server: alleen de eigenaar, de schakelaar, fit en signaal, wachtrij, opt-out, kennisbank (`acquisitie/toets.mjs:10-116`) |
| `webaanvraag/toets.mjs` | ja | Keuring, ronde met nagebootste Cloudflare, belletje, tweede ronde, Vandaag, de klik, geen klant of kans vanzelf, de rem van 25 (`webaanvraag/toets.mjs:12-93`) |

In de keten: alle zes staan in `toets:keten` (`package.json:18`); los ook als `toets:salesapp`, `toets:acquisitie`, `toets:salesdb`, `toets:kansen`, `toets:opvolgen`, `toets:webaanvraag` (`package.json:90`, `package.json:97`, `package.json:163-164`, `package.json:177-178`).

**Wat de toetsen niet dekken, voor zover te zien**

- Het scherm Opvolgen in Command (`app.js:8565-8773`) en de schermen van DZT Sales behalve de volgende actie; de kanban, de klantenlijst en het klantdossier hebben geen toets gevonden.
- De notitie bij een kans (`POST /api/kansen/:id/notitie`) heeft in de kopregels geen eigen blok.
- De vier scripts (`scripts/salesapp.mjs`, `scripts/opvolgen.mjs`, `scripts/webaanvraag.mjs`, `scripts/sales-import.mjs`).
- Het AI-voorstel tot en met het concept in `mail_drafts`: de kopregels noemen alleen prompt en keuring (`salesapp/toets.mjs:85`).
- Acceptatieproef F (de steekproef op echte data) draait niet in de toets (`salesdb/toets-kansen.mjs:2`).
