# PDO-05 De kopieerronde uit Drive

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak haalt van gekoppelde documenten een eigen kopie uit Drive: Google-documenten als PDF, andere bestanden zoals ze zijn.
- **Stand in v1:** aan als taak `document-kopie` (`server.mjs:1944-1945`); zonder de leestoestemming van Drive leest de taak niets en zet hij de stand `geen_toestemming` (`documenten/routes.mjs:145-149`). Of de toestemming in productie gegeven is: `[onbekend]`.
- **Wie:** geen gebruiker; de taak.
- **Schermen:** geen scherm; de uitkomst staat als `kopie_stand` in het vak Bestanden (PDO-01).
- **Routes, functie of taak:** taak `document-kopie` met `kopieRonde` (`documenten/routes.mjs:141-191`); token via `drive.toegang` met het geheim `google-drive-lezen` (`documenten/routes.mjs:18`, `server.mjs:1945`).
- **Regels:** hooguit tien documenten per ronde met stand `wacht` of `geen_toestemming` en niet `vervallen`, wie het langst niet geprobeerd is eerst (`documenten/routes.mjs:143`). Hooguit vijf minuten per ronde; wat overblijft, wacht (`documenten/routes.mjs:156`, `documenten/routes.mjs:159`). Per aanvraag aan Drive een time-out van 120000 ms (`documenten/routes.mjs:151`). Een map wordt `geen_bestand`; een gewoon bestand boven `MAX_KOPIE` (25 MB) wordt `te_groot`; het lezen breekt af boven die grens (`documenten/routes.mjs:17`, `documenten/routes.mjs:164-173`). Een leeg bestand wordt `fout` (`documenten/routes.mjs:174`). Een 403 met `exportSizeLimitExceeded` is `te_groot`; 401 of 403 is `geen_toestemming`; 5xx, 429, time-out of geen verbinding zet terug op `wacht`; de rest is `fout` (`documenten/routes.mjs:153`, `documenten/routes.mjs:183-187`). De kopie wordt overschreven per document met bytes, sha256, type en `modifiedTime` van Drive (`documenten/routes.mjs:177-179`). Alleen lezen in Drive (`documenten/routes.mjs:139`).
- **Gegevens:** leest en schrijft `documenten` (`kopie_stand`, `kopie_op`); schrijft `document_kopie`.
- **Toets:** `documenten/toets.mjs:65`, `documenten/toets.mjs:80` (5xx is tijdelijk).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `kopieRonde`, `MAX_KOPIE`, `LEES_GEHEIM`, taak `document-kopie` | `documenten/routes.mjs:141`, `documenten/routes.mjs:17`, `documenten/routes.mjs:18`, `server.mjs:1945` |
