# Mail: Stand-up 11 december: samenvatting en taken, en de uitnodiging voor de dagelijkse stand-up (Jona)

- **Wat het is:** de samenvatting en taakverdeling van de eerste stand-up (11 december 2026), en de agenda-uitnodiging.
- **Van / aan / cc:**
  - samenvatting: van Jona; aan Losseny, Mahir en Jakub; geen cc;
  - uitnodiging: van Jona; aan Losseny, Jakub en Mahir; cc Dennie.
- **Datum en tijd** (Nederlandse tijd): samenvatting vrijdag 11 december 2026, 11:19 (10:19 UTC); uitnodiging 11:33 (10:33 UTC).
- **Waar het origineel staat:** Gmail, "Stand-up 11 december: samenvatting en taken" (thread-id `1a2649dc31344d82`) en
  "Invitation: Dagelijkse stand-up @ Weekly from 9:30am to 9:45am on weekdays (CET)" (thread-id `1a264aa60d612fe7`).
- **Bijlagen:** de uitnodiging bevat een agenda-item met een Meet-link; niet overgenomen (persoonlijke link).
- **Opgehaald door:** Claude, 11 december 2026, op verzoek van Losseny ("haal mijn mails op").
- **Weggelaten:** de uitnodiging zelf (alleen de kern hieronder). Verder ongewijzigd.
- **Verwant:** het voorstel en de reacties: [2026-12-07-voorstel-dagelijkse-standup-jona.md](2026-12-07-voorstel-dagelijkse-standup-jona.md).

---

## Samenvatting (letterlijk)

> Hoi allemaal,
>
> Hieronder de samenvatting en taakverdeling van de stand-up van vanochtend.
>
> *Samenvatting*
>
> De focus ligt vandaag op de Sherpa-migratie. Net2 gaat van de oude NUC (Windows 10, v6.00) naar de nieuwe NUC (Windows 11). Direct migreren lukt niet: Windows 11 heeft geen PowerShell 2.0 meer, waardoor de SQL-database niet geïnstalleerd kan worden. Een back-up werkt alleen op dezelfde versie, dus we werken de oude NUC stap voor stap bij tot v7 en zetten die back-up daarna op de nieuwe NUC. Er worden vooraf back-ups gemaakt die ook buiten de NUC worden opgeslagen, zodat we altijd terug kunnen. De werkwijze komt daarna als handleiding op het portaal.
>
> Neryx is in de huidige versie instabiel en heeft weinig logging. Daarom is er een WBSO-aanvraag ingediend voor een v2 die vanaf de grond wordt opgebouwd. Daarin pakken we 5 van de 10 technische knelpunten op, naast de huidige versie, met 2027 als doel.
>
> Het portaal is rommelig: veel tickets zonder eigenaar en veel dubbele informatie. Iedereen wordt gevraagd om feedback op de werkwijze te geven. Dennie komt volgende week.
>
> *Losseny*
>
>    - Sherpa-migratie: back-up maken, stap voor stap bijwerken naar v7, importeren op de nieuwe NUC en testen
>    - Wachten op antwoord van Paxton
>    - De migratie daarna als handleiding op het portaal zetten
>    - Sea Huntress afmaken
>    - Als er tijd over is: onderzoek voor Neryx voorbereiden
>    - Wachten op antwoord op de WBSO-aanvraag
>    - Feedback geven op de Neryx coding convention
>    - Volgende week met Dennie zitten over Neryx
>
> *Mahir*
>
>    - Verder met ASWF
>    - TeamViewer bijwerken bij de winkels van Circet en bij MY Amara, en in het portaal noteren hoe het ging
>    - Gaat MY Amara offline: melden bij Losseny, die stuurt Scott een bericht
>    - Daarna bij Losseny om meer werk vragen, als er tijd is
>
> *Jakub*
>
>    - De twee open tickets oppakken
>    - De ticketlijst van Losseny oppakken
>    - Reageren op de mail over de agenda
>
> *Jona*
>
>    - Meekijken met ASWF en met Sherpa
>    - Het portaal opruimen: ongeveer 60 tickets zonder eigenaar toewijzen en dubbele tickets weghalen
>    - Een paar mails versturen
>    - De Neryx coding convention afmaken
>    - De agenda-uitnodigingen versturen zodra iedereen op de mail heeft gereageerd
>    - Blokkade: wacht nog op de YubiKey
>
> *Team*
>
>    - Een moment plannen om het portaal en de klantinformatie te ordenen
>
> Klopt er iets niet, of mist er iets? Laat het weten.

## Uitnodiging (kern)

"Dagelijkse stand-up", wekelijks op werkdagen van 9:30 tot 9:45 (CET), via Google Meet. Uit de omschrijving: *"Korte
dagelijkse stand-up: waar ben je mee bezig, wat pak je vandaag op en waar loop je vast."*

---

**Wat niet klopt** (Gevonden, Claude, 11 december 2026; nog niet aan Jona gemeld):
- "stap voor stap bij tot v7": sinds het antwoord van Paxton (11 december 2026, 09:36) is het doel 6.09; zie
  [../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md](../../../klanten/my-sherpa/net2/antwoorden-van-paxton.md) §2o en §2p.
- "er is een WBSO-aanvraag ingediend": SubVice schrijft de aanvraag nog; eerst komt een concept ter review, deadline
  18 december 2026 ([../../../wbso/mail/2026-12-11-subvice-roadmap-ontvangen-en-ketenmachtiging.md](../../../wbso/mail/2026-12-11-subvice-roadmap-ontvangen-en-ketenmachtiging.md)).

**Taken op naam van Losseny** (gezegd door Jona in de samenvatting): zie hierboven. Nieuw ten opzichte van dzt-personal:
"Sea Huntress afmaken" en "Feedback geven op de Neryx coding convention" (nog niet als taak vastgelegd).
