# Overleg — Meeting notes 03 dec - KNHS en andere projecten (3 december 2026)

- **Wat het is:** de mail van Dennie Zaad met het verslag van het teamoverleg van 3 december 2026 (KNHS, kennisbank en monitoring, Sherpa, Haarlem, portaal), met volgende stappen per persoon.
- **Van / aan / cc:** van Dennie Zaad; aan Losseny Diaby en Jona Van der Kroon; geen cc.
- **Datum en tijd:** donderdag 3 december 2026, 18:19 (Nederlandse tijd; in Gmail 17:19 UTC).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Meeting notes 03 dec - KNHS en andere projecten", thread-id `1a23ceb9e24d37be`.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026.
- **Verwant bestand:** [../2026-12-03-verslag-teamoverleg.md](../2026-12-03-verslag-teamoverleg.md) (bron B28) bevat hetzelfde verslag zoals Losseny het op 3 december 2026 doorgaf. Verschillen: de mail heeft bovenaan een samenvattende alinea van twee zinnen en een onderdeel "Begeleiding stagiair Jacob"; beide ontbreken in B28. De rest van de tekst is woordelijk gelijk. Wat in B28 als [onbekend] staat en nu bekend is: afzender Dennie Zaad, geadresseerden Losseny en Jona, datum en tijd van de mail, vindplaats (Gmail, thread-id hierboven), en de datum van het overleg (het onderwerp zegt "03 dec").
- **Let op:** het onderdeel over Jacob gaat over het functioneren van een stagiair. Volgens de volgende stappen deelt Dennie het notetaker-verslag "zonder het stuk over Jacob"; dit bestand is dus niet bedoeld om verder te delen.

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; de woorden zijn niet gewijzigd.

> KNHS-upgrade: test morgen met testlicentie en rollback, LPR-camera's blijven het risico. Sherpa Paxton-migratie naar nieuwe NUC wordt morgen 15:00 met z'n vieren afgestemd, liefst niet op vrijdagmiddag uitvoeren.
>
> Begeleiding stagiair Jacob
>
> - Jacob deed bijna 4 uur over een taak van een half uur: set-up stond klaar en er lag een uitgebreid stappenplan, hij las het niet goed.
> - Jona Van der Kroon vroeg hem voortaan op te schrijven wat het probleem is, bij wie het ligt en wat hij nodig heeft, en een duidelijk ja of nee te geven.
>
> KNHS upgrade: stand en voorbereiding
>
> - Camera draait, maar geeft een imaging-error in de eBUS-player; Mahir Ezmar kijkt er morgen op kantoor samen naar, na zijn klus bij Port of Rotterdam.
> - Mahir Ezmar wil morgen op kantoor een test-upgrade uitvoeren; Jacob heeft de installers klaargezet. Mahir Ezmar krijgt als het goed is maandag toegang bij de klant.
> - De upgrade zelf is routine; het onzekere deel zijn de LPR-camera's, die niet op kantoor na te bootsen zijn.
> - Testlicentie voor 2022 Express is volgens Dennie Zaad waarschijnlijk niet meer te krijgen (max. circa 3 versies terug); anders de dichtstbijzijnde licentie.
> - Adviezen voor de upgrade:
>   - Hikvision bellen en online zoeken naar LPR-compatibiliteit; firmware LPR-camera niet updaten
>   - Legacy device packs meeinstalleren; upgraden met testlicentie, niet de huidige licentie, zodat er een fallback is
>   - Rollback-optie hebben; nagaan of 2023 R1 direct naar 2026 R1 kan of een tussenstap nodig is
>   - Bij Piet nagaan of het administrator-account van de installatie beschikbaar is (databaserechten, eerder vaker misgegaan)
> - Iedereen werkt de KNHS-tickets bij met wie wat gedaan heeft; communicatie met Piet alles op papier, omdat hij half communiceert.
>
> Kennisbank en monitoring
>
> - Het KNHS-onderzoek van Mahir Ezmar moet in de kennisbank; die vormt de basis voor een zelfgehoste LLM die eerstelijns support kan oppakken.
> - Bij klant Hens komen 181 losse monitoring-alerts binnen, vooral van NeoX24; waarschijnlijk staan de agent-parameters raar en heeft hij geen restricties.
> - Iemand moet een check bij Hens inplannen, niet per se deze week; alles lijkt te draaien maar echte problemen vallen weg in de ruis.
> - Idee: de kennisbank koppelen aan de agent; de portal zit al aan de kennisbank.
>
> Sherpa: Paxton naar nieuwe NUC
>
> - Paxton-systeem met database moet naar een nieuwe NUC, met het IP-adres van de oude NUC zodat de controllers ernaartoe verbinden.
> - Dennie Zaad sprak de CTO al; eerst afstemmen wat ze willen en of er haast is (is de oude NUC kapot?).
> - Migratie op vrijdagmiddag vindt Dennie Zaad gevaarlijk: deuren van de boot hangen eraan. Zonder haast liever plan maken en volgende week op een avond uitvoeren.
> - Dennie Zaad is volgende week in Spanje en overdag minder bereikbaar; goede test of toegang en data voor het team goed geregeld zijn.
>
> Ticket Super Yacht Hub Haarlem
>
> - Issues: BITS-service, security exception communication errors in Milestone-logs en recording state flaps op meerdere camera's (burst van zes tegelijk).
> - Misschien kan Jacob ernaar kijken; eerst met AI een uitgebreid troubleshoot-document maken, niet te voorgekauwd, als test voor hem.
>
> Portal en extra capaciteit
>
> - Jona Van der Kroon vindt de zelf gebouwde portal (code in GitHub) werkend maar technisch fragiel, 'vliegtuig van duct tape'; Dennie Zaad vraagt het team het te verbeteren.
> - Bij nood kan Pien helpen met camera's als het fatsoenlijk betaalt; een klasgenoot van Jona Van der Kroon kan kijken of er een plek is.
>
> Volgende stappen
>
> - (Jona) Piet bellen over de communicatie en de toegang voor Mahir Ezmar op maandag 7 december
> - (Dennie Zaad) Notetaker-verslag delen (zonder het stuk over Jacob)
> - (Losseny) Met Mahir Ezmar zitten op zondag 6 december om de upgrade door te nemen
> - (Losseny) Morgenmiddag (4 december) met de CTO van Sherpa afstemmen en dit documenteren in het portaal
> - (Dennie Zaad) Teams-overleg van een half uur met z'n vieren inplannen op 4 december rond 15:00 over Sherpa
> - (Jona Van der Kroon) Mahirs KNHS-artefact in de kennisbank zetten
> - (Jona Van der Kroon) Testlicentie 2022 Express regelen, eventueel via Sjaan, anders dichtstbijzijnde licentie
> - (Jona Van der Kroon) Desnoods op 4 december met Mahir Ezmar support bellen over upgradepad 2023 R1 naar 2026 R1
> - (Losseny Diaby) Eventueel vandaag Sherpa-ticketdata checken, inloggen op de NUC, gegevens verifiëren en back-up maken
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- **Losseny is de geadresseerde (Aan),** samen met Jona. De mail is een verslag; de vragen zitten in de lijst "Volgende stappen".
- Stappen op naam van Losseny (letterlijk):
  - "(Losseny) Met Mahir Ezmar zitten op zondag 6 december om de upgrade door te nemen" (KNHS).
  - "(Losseny) Morgenmiddag (4 december) met de CTO van Sherpa afstemmen en dit documenteren in het portaal".
  - "(Losseny Diaby) Eventueel vandaag Sherpa-ticketdata checken, inloggen op de NUC, gegevens verifiëren en back-up maken" (vandaag is 3 december 2026; "eventueel").
- Voor iedereen: "Iedereen werkt de KNHS-tickets bij met wie wat gedaan heeft".
- Zonder eigenaar: "Iemand moet een check bij Hens inplannen, niet per se deze week"; het ticket van Super Yacht Hub Haarlem ("Misschien kan Jacob ernaar kijken").
- Stappen van anderen: Jona (Piet bellen; KNHS-artefact in de kennisbank; testlicentie 2022 Express; desnoods support bellen op 4 december), Dennie (verslag delen; Teams-overleg op 4 december rond 15:00 inplannen).
- **Ticket- of projectnummers:** staan niet in de mail. Klanten: KNHS, Hens (Henz), Sherpa, Super Yacht Hub Haarlem, Port of Rotterdam (alleen genoemd).
