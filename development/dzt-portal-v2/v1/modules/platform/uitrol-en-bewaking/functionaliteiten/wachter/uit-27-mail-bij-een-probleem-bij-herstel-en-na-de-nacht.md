# UIT-27 Mail bij een probleem, bij herstel en na de nacht

**Module:** [Uitrol en bewaking](../../uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de wachter stuurt de eigenaar een mail ("DZT systeemrapport") bij een nieuw probleem, opnieuw als het erger wordt, één als het weer goed is en één na de stille uren met wat er in die tijd gebeurde.
- **Stand in v1:** aan, tenzij het bestand `logs/wachter.mail-uit` bestaat (UIT-31).
- **Wie:** de ontvanger is een vast adres in de code (`wachter.mjs:41`; namen niet overgenomen).
- **Schermen:** geen scherm; een mail in HTML en platte tekst.
- **Routes, functie of taak:** geen route; `volgende` (`wachter.mjs:94-113`), `mailTekst` (`wachter.mjs:204-301`), `stuur` (`wachter.mjs:349-362`), het mailblok in `ronde` (`wachter.mjs:412-414`).
- **Regels:**
  - Mailen mag buiten de stille uren (voor 08:00 en vanaf 20:00 Amsterdamse tijd is stil) en zolang er die dag minder dan 4 mails zijn (`wachter.mjs:48`, `wachter.mjs:97`, `wachter.mjs:42`).
  - Een nieuw probleem krijgt één mail; hetzelfde probleem geen tweede. Wordt de soort erger (`krap` 1, `traag` 2, `tunnel` 3, `weg` 4), dan opnieuw (`wachter.mjs:44`, `wachter.mjs:100-103`).
  - Is het probleem voorbij en was er gemaild, dan een mail "hersteld"; was er niet gemaild of mag mailen niet, dan gaat het probleem naar de nachtlijst (hooguit 20) (`wachter.mjs:104-109`).
  - Staat er iets op de nachtlijst, is er geen probleem en mag mailen, dan één mail "nacht" (`wachter.mjs:110`).
  - De acties van de wachter bij een probleem worden bewaard met de tijd, de laatste 6 (`wachter.mjs:102`).
  - Mislukt het versturen, dan gaat de teller terug en blijft het probleem als niet gemaild staan (`wachter.mjs:414`). De stand `onbekend` van de verzending telt als verstuurd (`wachter.mjs:360`).
  - Verzenden gaat via `stuurViaRelay` uit `klantportaal/smtp.mjs` met het geheim op de plek `smtp-relay`; zonder dat geheim of met een afzender buiten het eigen domein: `mail_mislukt` (`wachter.mjs:354-358`).
  - De mail bevat de kop, de uitleg, de gebeurtenissen met de acties, vier tegels met de meting van nu en hun kleur tegen de grens en de zwaarste programma's (`wachter.mjs:193-201`, `wachter.mjs:231-243`, `wachter.mjs:255-282`). Programmanamen krijgen een leesbare naam uit een vaste lijst (`wachter.mjs:183-186`).
  - De mail laadt het logo van het adres van het portaal (`wachter.mjs:172`, `wachter.mjs:287`).
  - De stand staat in `logs/wachter-stand.json`, geschreven naast het bestand en dan hernoemd (`wachter.mjs:446`).
- **Gegevens:** geen tabellen; `logs/wachter-stand.json`.
- **Toets:** `wachter-toets.mjs:20` (overdag), `:28` (nacht), `:33` (nog bezig om 08:00), `:38` (hooguit 4 per dag), `:53` (mailtekst).
- **Zekerheid:** `[gecontroleerd]`; `stuurViaRelay` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `volgende`, `stilUur`, `ERNST` | `wachter.mjs:94`, `wachter.mjs:48`, `wachter.mjs:44` |
| `mailTekst`, `tegels`, `mooiNaam` | `wachter.mjs:204`, `wachter.mjs:193`, `wachter.mjs:186` |
| `stuur` | `wachter.mjs:349` |
