# KTM-32 Mailconcepten: opvolgen, betaalherinnering en taakmail

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na Ja zet het Kantoor een mail als concept in Gmail: een opvolgmail bij een verstuurde offerte (sales), een betaalherinnering bij een openstaande factuur (boekhouder), of een taak voor een van drie vaste mailontvangers (Chief). De nieuwe mail van de secretaris staat in KTM-17.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** voorgesteld door sales, boekhouder of Chief (code); Ja van de eigenaar.
- **Schermen:** het voorstel in het gesprek, met onderwerp en tekst.
- **Routes, functie of taak:** keuring `opvolgen` en `herinnering` (`kantoor/kern.mjs:543-554`); `doeZelf` takken `nieuwemail`, `opvolgen`, `herinnering` (`kantoor/motor.mjs:778-787`) en `taakmail` (`kantoor/motor.mjs:706-720`); `maakNieuweMail` (`kantoor/motor.mjs:508-520`); `mailCollega` (`kantoor/motor.mjs:501-506`).
- **Regels:** opvolgen en herinnering alleen bij een offerte of factuur uit de context met een adres en dat adres is het adres waar de eigenaar hem zelf naartoe mailde (`kantoor/kern.mjs:546-549`, `kantoor/bronnen.mjs:322-328`). Onderwerp hooguit 200, tekst hooguit 3000, met de getallentoets (`kantoor/kern.mjs:550-552`). Bij Aanpassen mag het adres veranderen, in een geldige vorm en nooit het eigen adres (`kantoor/kern.mjs:718-723`). De taakmail: het adres uit de instelling `mailteam` of een actieve gebruiker met die voornaam, precies één, nooit uit een model (`kantoor/motor.mjs:496-506`); niet gevonden geeft een zin met het commando om het vast te zetten (`kantoor/werkwoord.mjs:26`). Bij een ontvanger buiten het eigen domein gaat de titel van de rij niet mee (`kantoor/werkwoord.mjs:179-184`). Het concept komt in het postvak van de eigenaar in DZT Mail en daarna in Gmail; geen postvak geeft een fout; Gmail niet gekoppeld laat het concept in DZT Mail staan (`kantoor/motor.mjs:508-520`). Versturen doet de eigenaar.
- **Gegevens:** leest `offerte_mail`, `factuur_mail`, `instelling`, `gebruiker`, `mailboxes`; via DZT Mail `mail_drafts`.
- **Toets:** `kantoor/toets.mjs:791`; `kantoor/toets-werkwoord.mjs:137`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `opvolgen`/`herinnering` in `keurEen`, `maakNieuweMail`, `mailCollega`, `geenAdres`, tak `taakmail` | `kantoor/kern.mjs:544`, `kantoor/motor.mjs:508`, `kantoor/motor.mjs:501`, `kantoor/werkwoord.mjs:26`, `kantoor/motor.mjs:708` |
