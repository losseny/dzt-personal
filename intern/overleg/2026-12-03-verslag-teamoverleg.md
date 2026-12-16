# Bron B28 — Verslag van een teamoverleg: KNHS, kennisbank en monitoring, Sherpa, Haarlem, portaal

- **Wat:** een samenvatting van een teamoverleg in zes onderdelen, met volgende stappen per persoon. Letterlijk
  overgenomen zoals Losseny hem doorgaf, inclusief de afsluiting "With kind regards,".
- **Afzender en schrijver:** [onbekend]. Het slot ("With kind regards,") wijst *waarschijnlijk* op een mail. Of dit het
  notetaker-verslag is dat Dennie zou delen, of een andere samenvatting: [onbekend].
- **Deelnemers:** volgens de tekst in elk geval Dennie Zaad, Jona Van der Kroon, Mahir Ezmar en Losseny Diaby
  ("met z'n vieren"); Jacob, Piet, Pien en Sjaan worden genoemd. Volledige lijst: [onbekend].
- **Aangeleverd door:** Losseny, op 3 december 2026, in een sessie met Claude Code.
- **Datum van het overleg:** *waarschijnlijk* 3 december 2026, afgeleid uit "Morgenmiddag (4 december)" in de volgende
  stappen; niet expliciet in de tekst.
- **Waar het origineel staat:** ~~[onbekend].~~ Gmail van Losseny, onderwerp "Meeting notes 03 dec - KNHS en andere
  projecten", thread-id `1a23ceb9e24d37be` (aangevuld op 4 december 2026 door Claude, uit de mailbox van Losseny).
- **Aanvulling van 4 december 2026:** de afzender is **Dennie Zaad**, aan Losseny en Jona, geen cc, op **donderdag
  3 december 2026, 18:19**; het overleg was op 3 december 2026. De mail bevat een openingsalinea van twee zinnen en een
  onderdeel over de begeleiding van een stagiair die in de tekst hieronder ontbreken; de volledige mail staat in
  [mail/2026-12-03-meeting-notes-knhs-en-andere-projecten.md](mail/2026-12-03-meeting-notes-knhs-en-andere-projecten.md).
- **Waarom het hier staat:** bron van de stand en de acties in
  [../../klanten/knhs/knhs.md](../../klanten/knhs/knhs.md), `~/Projects/dzt-personal/klanten/my-sherpa/my-sherpa.md` (buiten deze repo, sinds 4 december 2026),
  [../../klanten/henz/henz.md](../../klanten/henz/henz.md), [../../klanten/harlem/harlem.md](../../klanten/harlem/harlem.md)
  en [../internal/dzt-portal.md](/Users/losseny/Projects/roadmap/internal/dzt-portal.md).

De tekst hieronder is ongewijzigd.

---

KNHS upgrade: stand en voorbereiding

Camera draait, maar geeft een imaging-error in de eBUS-player; Mahir Ezmar kijkt er morgen op kantoor samen naar, na zijn klus bij Port of Rotterdam.
Mahir Ezmar wil morgen op kantoor een test-upgrade uitvoeren; Jacob heeft de installers klaargezet. Mahir Ezmar krijgt als het goed is maandag toegang bij de klant.
De upgrade zelf is routine; het onzekere deel zijn de LPR-camera's, die niet op kantoor na te bootsen zijn.
Testlicentie voor 2022 Express is volgens Dennie Zaad waarschijnlijk niet meer te krijgen (max. circa 3 versies terug); anders de dichtstbijzijnde licentie.
Adviezen voor de upgrade:
Hikvision bellen en online zoeken naar LPR-compatibiliteit; firmware LPR-camera niet updaten
Legacy device packs meeinstalleren; upgraden met testlicentie, niet de huidige licentie, zodat er een fallback is
Rollback-optie hebben; nagaan of 2023 R1 direct naar 2026 R1 kan of een tussenstap nodig is
Bij Piet nagaan of het administrator-account van de installatie beschikbaar is (databaserechten, eerder vaker misgegaan)
Iedereen werkt de KNHS-tickets bij met wie wat gedaan heeft; communicatie met Piet alles op papier, omdat hij half communiceert.


Kennisbank en monitoring

Het KNHS-onderzoek van Mahir Ezmar moet in de kennisbank; die vormt de basis voor een zelfgehoste LLM die eerstelijns support kan oppakken.
Bij klant Hens komen 181 losse monitoring-alerts binnen, vooral van NeoX24; waarschijnlijk staan de agent-parameters raar en heeft hij geen restricties.
Iemand moet een check bij Hens inplannen, niet per se deze week; alles lijkt te draaien maar echte problemen vallen weg in de ruis.
Idee: de kennisbank koppelen aan de agent; de portal zit al aan de kennisbank.


Sherpa: Paxton naar nieuwe NUC

Paxton-systeem met database moet naar een nieuwe NUC, met het IP-adres van de oude NUC zodat de controllers ernaartoe verbinden.
Dennie Zaad sprak de CTO al; eerst afstemmen wat ze willen en of er haast is (is de oude NUC kapot?).
Migratie op vrijdagmiddag vindt Dennie Zaad gevaarlijk: deuren van de boot hangen eraan. Zonder haast liever plan maken en volgende week op een avond uitvoeren.
Dennie Zaad is volgende week in Spanje en overdag minder bereikbaar; goede test of toegang en data voor het team goed geregeld zijn.


Ticket Super Yacht Hub Haarlem

Issues: BITS-service, security exception communication errors in Milestone-logs en recording state flaps op meerdere camera's (burst van zes tegelijk).
Misschien kan Jacob ernaar kijken; eerst met AI een uitgebreid troubleshoot-document maken, niet te voorgekauwd, als test voor hem.


Portal en extra capaciteit

Jona Van der Kroon vindt de zelf gebouwde portal (code in GitHub) werkend maar technisch fragiel, 'vliegtuig van duct tape'; Dennie Zaad vraagt het team het te verbeteren.
Bij nood kan Pien helpen met camera's als het fatsoenlijk betaalt; een klasgenoot van Jona Van der Kroon kan kijken of er een plek is.


Volgende stappen

(Jona) Piet bellen over de communicatie en de toegang voor Mahir Ezmar op maandag 7 december
(Dennie Zaad) Notetaker-verslag delen (zonder het stuk over Jacob)
(Losseny) Met Mahir Ezmar zitten op zondag 6 december om de upgrade door te nemen
(Losseny) Morgenmiddag (4 december) met de CTO van Sherpa afstemmen en dit documenteren in het portaal
(Dennie Zaad) Teams-overleg van een half uur met z'n vieren inplannen op 4 december rond 15:00 over Sherpa
(Jona Van der Kroon) Mahirs KNHS-artefact in de kennisbank zetten
(Jona Van der Kroon) Testlicentie 2022 Express regelen, eventueel via Sjaan, anders dichtstbijzijnde licentie
(Jona Van der Kroon) Desnoods op 4 december met Mahir Ezmar support bellen over upgradepad 2023 R1 naar 2026 R1
(Losseny Diaby) Eventueel vandaag Sherpa-ticketdata checken, inloggen op de NUC, gegevens verifiëren en back-up maken
With kind regards,
