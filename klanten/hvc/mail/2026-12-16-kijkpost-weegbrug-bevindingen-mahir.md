# Mails: kijkpost weegbrug, bevindingen van Mahir en logbestanden van Arne (15 tot en met 17 december 2026)

- **Wat het is:** Arne geeft toestemming om te kijken, Dennie stuurt dat door, Mahir meldt wat hij vond en Arne stuurt de logs
- **Van / aan / cc:** 1) Arne Kooijman (HVC) aan Jona, door Dennie doorgestuurd aan Losseny, Mahir en support; 2) Mahir aan Arne, cc Dennie, Jona en Losseny; 3) Arne aan Mahir, zelfde cc
- **Datum en tijd:** 1) 15 december 2026, 16:07, doorgestuurd 16 december 2026, 08:29 (07:29 UTC); 2) 16 december 2026, 19:31 (18:31 UTC); 3) 17 december 2026, 15:43 (14:43 UTC)
- **Waar het origineel staat:** Gmail: 1) "Fwd: CCTV kijkposten", thread-id `1a27dc1e0359a780`; 2) en 3) "Re: CCTV kijkposten – bevindingen kijkpost weegbrug", thread-id `1a2801fca80c4f50`
- **Bijlagen:** bij 3) `HVC_logs.zip` (niet geopend)
- **Verwant:** [2026-12-07-cctv-kijkposten-dennie.md](2026-12-07-cctv-kijkposten-dennie.md); ticket SER-870
- **Opgehaald door:** Claude, 17 december 2026, op verzoek van Losseny (*"haal mijn mails van deze week op"*)
- **Weggelaten:** handtekeningen en geciteerde eerdere mails
- **Waarom het hier staat:** vervolg op de storing van 7 december 2026; Losseny staat in cc

## De mail (letterlijk)

### 1. Arne, 15 december, 16:07

Goedemiddag Jona,

Ik heb alleen terugkoppeling gehad van de weegbrug via Ramses Bolweg.
Daar kun je morgen sowieso naar kijken.
Is CCTV Kijkpost 8 (weegbrug) 10.1.120.48

Ik ben zelf morgenochtend slecht bereikbaar maar in de middag wel beschikbaar bij vragen.

Gr. Arne

### 2. Mahir, 16 december, 19:31

Hoi Arne,

Vanmiddag heb ik remote gekeken naar CCTV Kijkpost 8 bij de weegbrug (10.1.120.48). Excuses dat de gebruiker er een paar keer uit is gezet, dat kwam door mijn RDP-sessie.

Wat ik zag:
- De Smart Client (versie 2023 R2) crasht al sinds eind november bijna elke dag, onder andere ook op 10, 11, 12, 15 en 16 december.
- Vlak voor de crash van vannacht om 04:04 gaf Windows aan dat het geheugen bijna op was. Er draaiden toen twee Smart Clients tegelijk, die samen ruim 40 GB gebruikten. Op hetzelfde moment crashte ook de Intel-software van de videokaart.
- Na een herstart groeit het geheugengebruik van de Smart Client gestaag door.
- Daarnaast loopt de videodriver soms kort vast. Dat zou kunnen verklaren dat er af en toe een scherm wegvalt, maar dat is nog niet vastgesteld.

Ons vermoeden is een geheugenlek in de Smart Client 2023 R2. Dat is nog niet bevestigd. We hebben er een case voor aangemaakt bij Milestone.

Wat we jullie willen vragen:
1. Willen jullie de Smart Client op deze kijkpost bijwerken naar versie 2026 R2? De installer en een korte instructie staan in deze map: [link naar een gedeelde Drive-map weggelaten]
2. Ik heb de logs verzameld voor Milestone. Ze staan op MSSVR1 in C:\Temp\HVC. Via de PRA-portal kan ik ze niet downloaden. Kun je ze naar mij sturen? Daarna mag de map weg.
3. Wil de gebruiker bij vastlopen geen tweede Smart Client openen, maar de bestaande sluiten en opnieuw starten?

De logging in de Smart Client stond al aan, dus een volgende crash wordt ook vastgelegd.

De schijven op de servers en de SDI-kijkpost pakken we nog apart op.

### 3. Arne, 17 december, 15:43

Hoi Mahir,

Hierbij de logbestanden.

## Stand

SER-870 staat sinds 17 december 2026 op naam van **Mahir** (daarvoor Jona) [gecontroleerd in het portaal, 17 december 2026]. Geen actie
voor Losseny. Open bij Mahir: de logs bij de Milestone-case zetten; de update door Arne volgen; de SDI-kijkpost. Let op: geen servicecontract.

## Vervolg: Arne Kooijman, 22 december 2026, 14:51 (13:51 UTC) (aan Mahir, cc Dennie, Jona, Losseny en Daan Kranenburg van HVC; bericht `1a29e0601538c0fa`)

- **Wat het is:** Arne meldt dat hij de Smart Client 2026 R2 ook op de CCTV-kijkpost van de SDI heeft geïnstalleerd
- **Gmail:** onderwerp "Re: CCTV kijkposten – bevindingen kijkpost weegbrug", thread-id `1a2801fca80c4f50`
- **Bijlagen:** vijf afbeeldingen (`image.png`) uit de handtekening, niet geopend
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekening van Arne (met logo, telefoonnummer, adres, links en disclaimer van HVC) en het citaat van de mail van Mahir van 16 december 2026 (staat hierboven)

Goedemiddag Mahir,

Ter info ik heb Milestone XProtect Smart Client 2026 R2 ook geïnstalleerd op de CCTV kijkpost van de SDI.

Met vriendelijke groet,

Arne Kooijman

Process Control Engineer
