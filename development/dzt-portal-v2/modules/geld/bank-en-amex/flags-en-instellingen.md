# Bank en AMEX: flags en instellingen

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Deze module gebruikt geen `feature_flag`. Wat aan of uit kan, staat in `instelling`.

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `instelling` `amex_fleur_mail` `{ aan }` | De mail met het overzicht aan de boekhouder; uit is schaduw | `{"aan": true}` | `migraties/1330-amex-fleur-mail.sql:12`, `amex/fleurmail.mjs:32-35`, `amex/fleurmail.mjs:72-83` |
| `instelling` `amex_periode` `{ begindag }` | De eerste dag van de afschriftperiode, 1 tot en met 28 | geen rij; de code neemt 28 | `amex/amex.mjs:321`, `amex/amex.mjs:520` |
| `instelling` `amex_vergoeding` `{ iban, naam }` | De eigen rekening voor de vergoeding | geen rij | `amex/amex.mjs:323`, `amex/amex.mjs:526` |
| `instelling` `amex_drive` `{ map }` | De AMEX-map op Drive | geen rij; de code neemt een vaste map-id | `amex/amex.mjs:332`, `amex/amex.mjs:472` |
| `instelling` `declaratie_bundel` | Het adres van de boekhouder (gezet bij Declaraties) | niet in deze module | `amex/fleurmail.mjs:8`, `amex/fleurmail.mjs:41` |
| omgeving `UREN_PYTHON` | Het pad naar Python voor de PDF-lezer; anders een vast pad | niet gezet | `amex/pdf.mjs:12` |
| geheim `DRIVE_GEHEIM` (`google-drive-amex`) | De toestemming voor Drive; alleen de naam, de waarde staat in de geheimenstore | | `amex/amex.mjs:331` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Grootte van het verzoek `POST /api/bankinvoer` | 12.000.000 | `server.mjs:1621` |
| Grootte van het verzoek `POST /api/amexinvoer` | 4.200.000 | `server.mjs:1621` |
| Regels per bankbestand | 50.000 | `bank.mjs:223` |
| Regels per AMEX-bestand | 20.000 | `ritten.mjs:391` |
| Omschrijving bank | 500 tekens; tegenpartij 200; referentie 200 | `bank.mjs:65`, `bank.mjs:69`, `bank.mjs:72` |
| Betalingsvoorstellen | bijschrijvingen van de laatste 400 dagen, hooguit 500; hooguit 3 kandidaten | `bank.mjs:169`, `bank.mjs:177` |
| Geldinzicht | 6 maanden; top 10 over 90 dagen; per categorie 3 maanden | `bank.mjs:256`, `bank.mjs:273-274`, `bank.mjs:278` |
| Banktransacties lezen | hooguit 2000 | `bank.mjs:334` |
| In te delen | hooguit 1000 regels, 100 groepen; het scherm toont 25 | `bank.mjs:299`, `bank.mjs:306`, `sales/schermen.js:1248` |
| Begindag AMEX | 1 tot en met 28; standaard 28 | `amex/amex.mjs:33`, `amex/amex.mjs:321` |
| Perioden in de keuzelijst | 24 | `amex/amex.mjs:372` |
| Projecten in de keuzelijst | 1000 | `amex/amex.mjs:378` |
| Betaalbewijs bij een hotel | zelfde bedrag, hooguit 3 dagen ernaast | `amex/amex.mjs:163-164` |
| Agenda lezen | stukken van hooguit 31 dagen; zakelijke items vóór 18:00 (commentaar) | `amex/amex.mjs:172`, `amex/amex.mjs:178` |
| Voorstelronde | 100 regels; 3 eerdere keuzes per tegenpartij uit de laatste 5000; 8 afspraken per dag; 150 projecten; uren van 180 dagen; reden 200 tekens | `amex/amex.mjs:241`, `amex/amex.mjs:244`, `amex/amex.mjs:250`, `amex/amex.mjs:255`, `amex/amex.mjs:261`, `amex/amex.mjs:265`, `amex/amex.mjs:301` |
| Model op de server | `haiku`, 3 minuten | `server.mjs:1768`, `server.mjs:2024` |
| Uitzondering collega | tot en met 1 december 2026 | `amex/amex.mjs:25` |
| PDF-lezer | 60 s; uitvoer `1 << 25` bytes | `amex/pdf.mjs:24`, `amex/pdf.mjs:29` |
| Drive | 60 s per aanroep | `amex/amex.mjs:337` |
| Mail | werkdag 09:00 tot 18:00 Amsterdam; vanaf periode `2026-11`; reden 120 tekens | `amex/fleurmail.mjs:27`, `amex/fleurmail.mjs:20`, `amex/fleurmail.mjs:57` |
| Eigen rekening | naam 2 tot en met 70 tekens | `amex/amex.mjs:525` |

Op het toestel bewaart de module niets eigens; zie [offline en toestellen](offline-en-toestellen.md).
