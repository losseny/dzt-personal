# Offertes: verschillen tussen documentatie en code

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:337-338`: de eigen deals staan achter de flag (uit = 404); commentaar `sales.mjs:1-2`: offertes en, achter `sales.eigen_pipeline`, een eigen deal-tabel | De routes van de eigen pipeline zijn weg sinds 15 november 2026; kansen gaan via `salesdb/kansen.mjs` (`sales.mjs:1237`). `vlag` wordt in `sales.mjs` niet aangeroepen (`sales.mjs:19`) |
| `CLAUDE.md:338`: schrijven mag alleen een admin | Ook de rol techlead krijgt `offerte.schrijven` (`migraties/1560-techlead-rechten.sql:20`); akkoord zet alleen de eigenaar (`sales.mjs:243`) |
| Commentaar `migraties/1013-termijnen-en-verwijderen.sql:5` en `toets.mjs:1443`: zonder schema 50/40/10 | De standaard is 40/40/20 (`termijnen.mjs:15`); de toets controleert ook 40/40/20 (`toets.mjs:1444`) |
| `offertekit/HERKOMST.md:6` en `CLAUDE.md:344`: de kitbestanden zijn ongewijzigd overgenomen; `offerte_pdf.py:3`: "ongewijzigde kopie uit Drive" | Dezelfde `HERKOMST.md` beschrijft wijzigingen in `build.py` en `verify.py` op 26 oktober, 31 oktober en 24 november 2026, waarvan die van 24 november volgens de tekst nog niet in de kit in Drive staat (`offertekit/HERKOMST.md:18-31`) |
| `CLAUDE.md:350`: akkoord maakt één project met de taken Project Management en Travel hours | Akkoord gebruikt eerst een gekozen of zeker bestaand lopend project van de klant en maakt alleen anders een nieuw (`sales.mjs:287-318`); de gelezen sectie noemt dat niet |
| Commentaar `migraties/013-producten.sql:2-3`: de verkoopprijs is inkoop maal een vaste factor per soort | De prijs komt uit de tabel `prijsregel` per product of rol, met een terugval (`producten.mjs:25-34`, `migraties/1586-productdatabase.sql:1-11`); `983` en `1586` vervangen het eerdere recept |
| Commentaar `sales.mjs:1116`: `GET /api/conceptoffertes/:id/pdf` op het portaal via `PORTAAL_PAD` | `PORTAAL_PAD` bevat `conceptoffertes` (`server.mjs:267`): komt overeen. Genoemd omdat het niet in `PORTAAL_EIGENAAR_ROUTES` staat (`server.mjs:281-307`) |
| Commentaar `sales/schermen.js:961`: "de webpagina boven de PDF" | Op dezelfde regel staan na `//` ook `dossierKaart`, `betaalKaart`, `controle` en `versies`; die worden dus niet getoond, terwijl de functies en de kaart Controle wel worden opgebouwd (`sales/schermen.js:847-851`, `sales/schermen.js:888-892`) |
| `offerte-lang.mjs:6`: Wie is DZT is een concept tot de eigenaar de tekst keurt | De tekst gaat in elke lange offerte mee (`sales.mjs:105`); in de code staat niet of hij gekeurd is `[onbekend]` |
| `CLAUDE.md:221-228` noemt de verbodenlijst zonder grens | De verbodenlijst bij opstellen wordt afgekapt op vijftig termen (`sales.mjs:933`) |

Niet als verschil gevonden in de gelezen secties: de import (twee stappen, de PDF is de waarheid, het bedrag alleen uit de PDF, de klant
alleen zeker op FACTUUR AAN), het geldslot, MSRP, het eigen concept via de teamkoppeling, de prijsregels en leveranciers komen op de gelezen
punten overeen met de code.
