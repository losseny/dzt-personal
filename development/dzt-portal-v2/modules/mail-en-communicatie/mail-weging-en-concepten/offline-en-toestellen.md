# Mail-weging-en-concepten: offline en toestellen

**Module:** [Mail-weging-en-concepten](mail-weging-en-concepten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Herstelkopie van een concept.** In het opstelscherm van Command staat de tekst lokaal per gebruiker in `localStorage` onder `dzt-mail-herstel:<gebruiker>:<concept>` tot de server het bewaren bevestigt (`app.js:4418-4425`, `app.js:4460`). Pas na een positief antwoord heet het "Centraal bewaard" en gaat de lokale kopie weg (`app.js:4490`). Bij een conflict (409) overschrijft niets; de gebruiker kiest de serverversie of zet zijn tekst in een nieuw concept (`app.js:4506-4512`). Zonder opslag op het toestel alleen de server (`app.js:4424`).
- **Vooraf ophalen voor offline.** Command haalt vooraf de mailboxen, Je wacht op, de handtekeningen en hooguit twintig concepten op (`app.js:5350-5353`). Het commentaar zegt: een concept bewerken kan offline, de editor houdt een herstelkopie en bewaart zodra er verbinding is; een nieuw concept of een AI-concept kan alleen met verbinding (`app.js:5334-5339`). Het mechanisme van de wachtrij staat bij mail-kern (MLK-45).
- **Wachtrij.** Concepten en de acties van deze module staan niet in de wachtrij van Command; alleen Klaar, Heropen en een bak kiezen (`app.js:5340`).
- **Push.** De stille klantzaak kent push naar de toestellen van de eigenaar, maar de taak geeft geen sleutels mee (`mail/stil.mjs:181-192`, `server.mjs:2044`).
- **Command in het portaal.** Op het portaal bewaart Command niets in de browseropslag (`app.js:109-110`); of dat ook de herstelkopie uitschakelt, is hier niet nagezocht `[onbekend]`.
