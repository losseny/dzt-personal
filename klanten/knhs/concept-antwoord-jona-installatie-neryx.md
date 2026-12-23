# Concept: antwoord aan Jona over de installatie van Neryx bij KNHS

- **Wat het is:** antwoord van Losseny op de vraag van Jona of het kennisartikel over de installatie van Neryx klopt, en op de overname van SER-920
- **Aan / cc:** Jona; cc Dennie, zoals in de draad
- **Reageert op:** [de mail van Jona van 21 december 2026, 14:57](mail/2026-12-13-neryx-al-geinstalleerd-dennie.md), message-id `1a298e4b28025977`, thread-id `1a26ebfd5ede5abf`
- **Bronnen** [gecontroleerd 23 december 2026]: het kennisartikel "Neryx-agent installeren en configureren op de server van een klant" (portaal,
  id `40b9e45a5ddaafbe8768c5cded5e4f0b`, door Losseny, 16 december 2026, status Ongetest); `scripts/install-agent.ps1` in Neryx (`c264a95`):
  vingerafdruk van het certificaat in stap 1, `-FleetKey` alleen nodig met `-EnableSsh`, het voorbeeld met de rol Administrators.
- **Verbetering van Claude (23 december 2026):** eerder zei Claude dat het script zonder DZT-sleutel stopt. Dat klopt niet; alleen met `-EnableSsh`.
- **Besluit van Losseny (23 december 2026):** *"akkoord"* op het voorstel. Rol, aanwezigheid en het overzetten van het ticket staan als vraag in
  de lijst onder het concept.
- **Stand:** versie 3, **verstuurd** op 23 december 2026 om 15:32 (Losseny: *"stuur maar"*), message-id `1a2a351545dbc5e6`, in de draad `1a26ebfd5ede5abf`

## De mail

Hoi Jona,

Het kennisartikel klopt met het installatiescript zoals het nu is, maar het is nog niet in het veld getest. Test het daarom eerst op een NUC hier op kantoor, voordat jullie het bij KNHS installeren. Welke NUC jullie gebruiken, bepalen jullie zelf. Haal de testsite daarna weer weg uit Neryx. Let op vier dingen:

- In stap 1 toont het script de vingerafdruk van het certificaat van de server, met de vraag die te controleren. Dat staat niet in het artikel. Stuur mij die vingerafdruk, dan vergelijk ik hem met de server.
- Met alleen leesrechten in Milestone werkt de bewaking, maar de herstelacties niet. Bij de andere klanten staat de agent in de rol Administrators.
- KNHS draait XProtect 2026 R2. Of MilestonePSTools 25.2.61 daarmee werkt, is nog niet nagegaan. Kijk na de installatie of het aantal camera's klopt met de Management Client.
- De shell op afstand staat standaard aan. Stem met KNHS af of dat mag.

Gebruik -EnableSsh niet. Daarvoor is een DZT-sleutel nodig, en die is er nog niet. SSH kan later altijd nog worden aangezet.

Houd het hele proces bij, met elke stap die jullie doen en wat eruit komt, en stuur mij dat als Markdown- of pdf-bestand in de mail, zodat ik het kan controleren. Geef in de stand-up een korte update over hoe het staat.

Prima dat jij en Mahir SER-920 overnemen. Zet hem maar op jullie naam.

Groet,
Losseny

## Opmerkingen van Losseny

- **Versie 1** (23 december 2026): *"1. akkord 2. akkoord 3. akkoord 4. ik wil dat ze me op de hoogte door middel van status updates. ook wil ik dat de hele procese en stappen bij houden en die dan naar mij sturen zodat ik het kan controleren 5. akkoord laat hun het maar overzetten 6. vragen van mij. Zit dennie erbij in cc?? kan die key altijd nog toegevoegd worden?? 7. en ook wil dat ze dit eerst testen op een nuc hier op kantoor voordat ze het installeren bij de klant."* Verwerkt in versie 2: eerst testen op een NUC op kantoor, het proces bijhouden en opsturen, tussendoor updates, en "SSH kan later altijd nog worden aangezet". Antwoorden in het gesprek: Dennie zit in de draad; de sleutel kan later met de commando's uit het script, niet door het script opnieuw te draaien.
- **Versie 2** (23 december 2026): *"1. mogen ze zelf bepalen 2. ja 3. in stand up 4. als een markdown of pdf bestand in de mail"*. Verwerkt in versie 3.
