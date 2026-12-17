# Mail: veilige toegang via 4G tijdens servermigraties (17 december 2026)

- **Wat het is:** Dennie legt een idee voor en vraagt welke risico's Losseny en Jona zien
- **Van / aan / cc:** van Dennie; aan Losseny en Jona; geen cc
- **Datum en tijd:** donderdag 17 december 2026, 13:57 (12:57 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Veilige toegang via 4G tijdens servermigraties – wat denken jullie?", thread-id `1a2841496f901302`
- **Bijlagen:** geen; een link naar een USB-dongle (2E PowerLink MiFi 1), niet geopend
- **Opgehaald door:** Claude, 17 december 2026, op verzoek van Losseny (*"haal mijn mails van deze week op"*)
- **Weggelaten:** handtekeningen en geciteerde eerdere mails
- **Waarom het hier staat:** Dennie vraagt een mening van Losseny; raakt ook SER-907 (RustDesk op klantsystemen)

## De mail (letterlijk)

Hoi Losseny en Jona,

Wat vinden jullie van het idee om bij een servermigratie tijdelijk een 4G-router met eigen simkaart mee te leveren? Dan kunnen we op afstand bij de server als het netwerk van de klant nog niet werkt of als de server na een herstart niet meer opkomt.

Ik kwam deze USB-dongle <https://2e-world.com/en/wi-fi-6-in-your-pocket-a-review-of-the-2e-powerlink-mifi-1-4g-usb-router/?l=nl> tegen. Omdat veiligheid voor mij vooropstaat, denk ik nu aan een losse router zoals de Teltonika RUT241, alleen aangesloten op de aparte beheerpoort van de server (iDRAC of iLO).

De router zou zelf een VPN-verbinding naar ons opzetten. Alleen de betrokken collega’s krijgen na akkoord van de klant tijdelijk toegang via MFA. We loggen de sessies en laten de toegang na de afgesproken migratieperiode automatisch vervallen.

Zouden jullie dit veilig genoeg vinden om bij klanten in te zetten? Ik hoor vooral graag welke risico’s jullie nog zien, hoe we voorkomen dat iemand via de server verder het klantnetwerk in kan en of dit met onze huidige servers haalbaar is. Hoe zouden jullie het aanpakken?

Groet,
Dennie
