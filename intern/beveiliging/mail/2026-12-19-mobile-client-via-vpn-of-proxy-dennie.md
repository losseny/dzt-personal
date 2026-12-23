# Mail: Mobile Client bij klanten via VPN of proxy (19 december 2026)

- **Wat het is:** mail van Dennie aan Losseny, Mahir en Jona: de Milestone Mobile Server staat bij een aantal klanten rechtstreeks open op internet; hij wil een overzicht, per klant een voorstel (VPN of proxy met MFA) en eerst een test, te beginnen bij Henz
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Losseny, Mahir en Jona; geen cc
- **Datum en tijd:** zaterdag 19 december 2026, 19:21 (18:21 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Mobile Client bij klanten: naar een veiligere toegang via VPN of proxy", thread-id `1a28f899d29054d0`
- **Bijlagen:** geen
- **Verwant:** [alles on-prem via VPN met 2FA, dezelfde avond](2026-12-19-alles-on-prem-via-vpn-met-2fa-dennie.md); [het dossier Henz](../../../klanten/henz/henz.md)
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Dennie (twee keer)

## De mail (letterlijk)

Hoi Losseny, Mahir en Jona,

Bij een aantal klanten staat de Milestone Mobile Server rechtstreeks open
op internet, zodat de Mobile Client en de webclient van buitenaf werken.
Voorbeelden zijn camera.henzbv.nl, de server in Putten en
video.superyachthub.com bij Harlem. Dat werkt, maar dan hangt het
camerasysteem zelf aan internet. Na de beveiligingslekken van de afgelopen
weken wil ik daar naar een veiligere manier.

Wat ik wil
1. Een overzicht: bij welke klanten staat de Mobile Server (of een andere
poort van het camerasysteem) open naar buiten, op welke poort en met welk
certificaat. Zet het bij de documentatie van de klant in het portaal.
2. Per klant een voorstel voor een van twee routes:
- een VPN (bijvoorbeeld WireGuard of de VPN op de firewall van de klant),
zodat de app alleen werkt als je verbonden bent;
- of een proxy met een eigen login en MFA ervoor (zoals Cloudflare Tunnel
en Access, wat we zelf gebruiken), zodat de Mobile Server niet meer direct
bereikbaar is.
3. Eerst testen bij één klant, daarna uitrollen. Bij een klant zetten we
niets om voordat de gebruikers weten wat er voor hen verandert.

Losseny, wil jij de technische keuze uitwerken, ook of dit samen met Neryx
kan? Mahir en Jona, jullie het overzicht en het testen.

Henz als eerste
Bij Henz loopt de IT via Roy Elfering van Previder (r.elfering@previder.nl).
Mahir, jij kent Henz het best: wil jij samen met Losseny Roy bellen over de
VPN-mogelijkheden? Neem dit mee:
- Heeft Henz al een VPN (op de firewall of via Previder) die we voor de
Mobile Client kunnen gebruiken, of moet er iets bij?
- Kan het ook makkelijk werken voor Hans zelf en zijn familie, die op hun
telefoon meekijken? Voor hen moet het net zo simpel blijven als nu: één
keer instellen, daarna gewoon de app openen.
- Wat betekent het voor het certificaat van camera.henzbv.nl en de nieuwe
wachtwoorden van de Mobile Server.

Bespreek het nog niet met Hans. Zodra er een duidelijk voorstel ligt, neem
ik het na de vakantie met hem door.

Dank jullie wel!


## Vervolg: Jona, 21 december 2026, 14:57 (13:57 UTC) (aan Dennie, cc Losseny en Mahir; bericht `1a298e46b98ae3af`)

- **Wat het is:** Jona meldt dat hij en Mahir het overzicht per klant maken; geen vraag aan Losseny
- **Gmail:** onderwerp "Re: Mobile Client bij klanten: naar een veiligere toegang via VPN of proxy", thread-id `1a28f899d29054d0`
- **Bijlagen:** geen
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekening van Jona en het citaat van de mail van Dennie (staat hierboven)

Hoi Dennie,

Mahir en ik maken het overzicht per klant, met poort en certificaat, en
zetten het in het portaal bij de klant. We zetten niets om voordat de
gebruikers weten wat er verandert.
