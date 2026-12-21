# Bank en AMEX: verschillen tussen documentatie en code

**Module:** [Bank en AMEX](bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:707`: rechten `geld.lezen` en `bank.import` voor admin en finance | Alleen het account van de eigenaar houdt rechten die met `geld.` of `bank.` beginnen (`server.mjs:320-322`, `server.mjs:524`). `CLAUDE.md` zegt dat elders zelf ook (de alinea "Geld alleen voor de eigenaar" bij AMEX per maand) |
| `CLAUDE.md:514`: nog niet gebouwd "een mailvoorstel aan Fleur met bijlage" | De mail met het Excel-overzicht gaat vanzelf, achter een schakelaar die aan begint (`amex/fleurmail.mjs:38-70`, `server.mjs:2028`, `migraties/1330-amex-fleur-mail.sql:12`) |
| `CLAUDE.md:465`: AMEX per maand is "een regel, geen AI" | Voor wat na de regels open is, vraagt de code een taalmodel om een voorstel (`amex/amex.mjs:235-312`); `CLAUDE.md:508-513` beschrijft dat in dezelfde sectie |
| `CLAUDE.md:466-469`: de volgorde rit, onthouden, klantdag | De code heeft ook betaalbewijs, agenda en eerdere keuze (`amex/amex.mjs:125-149`); `CLAUDE.md:497-506` beschrijft die later |
| `CLAUDE.md:515`: scherm `#geld` | AMEX staat sinds de indeling van 1 december 2026 op de eigen tab `#amex` (`sales/schermen.js:1074-1077`, `sales/schermen.js:993-994`) |
| `CLAUDE.md:691` en commentaar `bank.mjs:216`: bankafschrift inlezen als CAMT.053 | Ook het tekstbestand van ABN AMRO (`bank.mjs:92-122`); `CLAUDE.md:675` noemt het in de sectie Financiën. De uitleg op het scherm noemt alleen CAMT.053 (`sales/schermen.js:1040`) |
| `CLAUDE.md:495`: geheim `uren-google-drive-amex` | De code noemt `google-drive-amex` (`amex/amex.mjs:331`). Of de geheimenstore er een voorvoegsel voor zet, is niet onderzocht `[onbekend]` |
| `CLAUDE.md:463`: CSV-export inlezen | Ook de PDF (`ritten.mjs:389-390`); `CLAUDE.md:475-479` beschrijft dat |
| `CLAUDE.md:711`: AMEX handmatig koppelen aan een rit of bon onder Geld | De route staat in `ritten.mjs:422` en het scherm in `ritten/schermen.js:238`; op de schermen van Geld is geen knop daarvoor gevonden |
| Commentaar `amex/fleurmail.mjs:12`: schaduw is "schakelaar uit" | Klopt met de code (`amex/fleurmail.mjs:49-51`); de migratie zet de schakelaar aan (`migraties/1330-amex-fleur-mail.sql:12`) |
| Commentaar `amex/amex.mjs:384`: betalingen aan AMEX zitten niet in de perioden | `GET /api/amexperioden` filtert niet; alleen de PDF-lezer laat de betaling weg (`amex/amex.mjs:389-390`, `amex/pdf.mjs:94`) |
| `migraties/021-bank-en-geld.sql:9`: formaat alleen `camt053` | `migraties/941-financien.sql:76-77` staat ook `abn_tab` toe |
| `migraties/017-ritten-export-factuur-amex.sql:62-63`: AMEX inlezen met `amex.import` | Geen route vraagt `amex.import`; inlezen kijkt naar de eigenaar (`ritten.mjs:169`) |
| `docs/` | Niet gericht doorzocht op deze module; alleen de treffers op `banktransacties` (`docs/DZT-Command-Center-Bouwplan-Claude-Code.md:190`, `:1788`) zijn gezien, zonder verschil vast te stellen |
