# MLK-52 De tweede Gmail-koppeling: concepten per persoon

**Module:** [Mail-kern](../../mail-kern.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** naast de sync van DZT Mail is er een tweede Gmail-koppeling per persoon, met een eigen token. Die maakt concepten (met of zonder pdf-bijlage, ook in een bestaand gesprek), werkt een concept bij, leest de conceptlijst, zoekt in Verzonden naar een verstuurde pdf, leest pdf-delen, labels en koppen van één bericht, de handtekening uit Gmail en volgt een klaargezet offerte- of factuurconcept. Er is geen verzendcode.
- **Stand in v1:** aan zodra iemand zijn Gmail koppelde via de agendakoppeling (soort `gmail`) (`gmail.mjs:11`, `gmail.mjs:124`, `gmail.mjs:149`). `[gecontroleerd]`.
- **Wie:** per persoon met een eigen token `uren-google-gmail-<id>` (`gmail.mjs:11`); welke routes het gebruiken, staat in de modules die het aanroepen.
- **Schermen:** geen eigen scherm; gebruikt door de conceptroutes van DZT Mail (`server.mjs:466`, `compose: gmail`), offertes, facturen, inkoop en anderen.
- **Routes, functie of taak:** `maakGmail` met `concept`, `conceptBestaat`, `conceptGesprekken`, `conceptLees`, `conceptBijwerken`, `zoekVerzonden`, `bijlage`, `pdfDelen`, `berichtLabels`, `handtekeningUitGmail`, `zoek`, `zoekGesprekken`, `kop` (`gmail.mjs:123-273`); `bouwBericht` (`gmail.mjs:97-120`); `volgConcept` (`gmail.mjs:280-295`); `handtekeningVan` (`gmail.mjs:28-40`). De server maakt het in `server.mjs:1713`.
- **Regels:** elk concept gaat eerst door de adrescontrole; een tweeling van een bekend adres gaat niet naar Gmail (`gmail.mjs:153-154`). Een concept met een grote pdf gaat via het upload-endpoint tot 35 MB, zonder gesprek (`gmail.mjs:159-163`). Timeout 30 000 ms, met bijlage of upload 120 000 ms (`gmail.mjs:125`, `gmail.mjs:163-164`). Een 404 geeft `null` (`gmail.mjs:129`). Een concept in de prullenbak telt als weg (`gmail.mjs:169-170`). De conceptlijst hooguit vier pagina's van 500; `volledig` alleen als alles gelezen is (`gmail.mjs:138-147`, `gmail.mjs:171-174`); per gebruiker hooguit eens per `CONCEPT_MS` (20 000 ms) gevraagd, gedeeld tussen gelijktijdige vragen en gewist na een eigen wijziging (`gmail.mjs:122`, `gmail.mjs:133-137`, `gmail.mjs:175-182`). `zoekGesprekken` gooit een fout bij meer dan tien pagina's, zodat een onvolledige lijst nooit als "weg" telt (`gmail.mjs:245-258`). `kop` leest alleen kopregels en de DKIM-uitkomst (`gmail.mjs:259-271`). `volgConcept` mag alleen de tabellen `offerte_mail` en `factuur_mail` raken: bestaat het concept niet meer, dan zoekt hij in Verzonden naar dezelfde pdf (sha256), anders na een wachttijd `weggegooid` (`gmail.mjs:275-295`). Het MIME-bericht zet een onderwerp met andere tekens in RFC 2047 en haalt regeleinden en aanhalingstekens uit de bijlagenaam (`gmail.mjs:88`, `gmail.mjs:112`). Zonder eigen handtekening krijgt een concept de standaard uit DZT Mail, anders een opgebouwde (`gmail.mjs:24-40`, `gmail.mjs:158`).
- **Gegevens:** leest `mail_signatures`, `app_users`, `gebruiker`; schrijft `offerte_mail` of `factuur_mail` in `volgConcept`.
- **Toets:** `mail/toets.mjs:1377` (concept in Gmail zetten); andere toetsen in de modules die het gebruiken (niet nagegaan).
- **Zekerheid:** `[gecontroleerd]`. Of dit bestand bij Mail-kern hoort, staat in [koppelingen](../../koppelingen.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakGmail`, `bouwBericht`, `volgConcept`, `handtekeningVan`, `CONCEPT_MS` | `gmail.mjs:123`, `gmail.mjs:97`, `gmail.mjs:280`, `gmail.mjs:28`, `gmail.mjs:122` |
