# Mail: alles on-prem, alleen bereikbaar via VPN met 2FA (19 december 2026)

- **Wat het is:** mail van Dennie aan Losseny en Jona: hij wil het portaal, de database en de eigen tools lokaal op kantoor laten draaien, alleen bereikbaar via VPN met 2FA, en vraagt een voorstel met kosten om op 5 januari 2027 te bespreken
- **Van / aan / cc:** van Dennie Zaad (dennie@dztechnologies.nl); aan Losseny en Jona; geen cc
- **Datum en tijd:** zaterdag 19 december 2026, 19:21 (18:21 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Alles on-prem, alleen bereikbaar via VPN met 2FA: denk mee", thread-id `1a28f8968a2086df`
- **Bijlagen:** geen
- **Verwant:** [Mobile Client bij klanten via VPN of proxy, dezelfde avond](2026-12-19-mobile-client-via-vpn-of-proxy-dennie.md); [veilige toegang via 4G bij servermigraties](../../mail/2026-12-17-4g-toegang-bij-servermigraties-dennie.md)
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Dennie (twee keer)

## De mail (letterlijk)

Hoi Losseny en Jona,

Ik wil niet afhankelijk zijn van de cloud. Uiteindelijk wil ik alles
on-prem, met goede beveiliging, zodat we er altijd bij kunnen. Ik vraag
jullie om daarover mee te denken.

Het portaal draait nu al op onze eigen machine op kantoor, maar is van
buiten bereikbaar via Cloudflare. Wat ik voor me zie:

- Het portaal, de database en onze eigen tools draaien lokaal op kantoor,
op hardware van ons. Ik wil daar best iets voor aanschaffen.
- Ze zijn alleen bereikbaar via VPN met 2FA, ook het portaal. Dus niet meer
via Cloudflare.
- Goede back-ups, en een plan voor als de stroom of de internetverbinding
op kantoor wegvalt.

Waar ik jullie mening over wil:

1. Welke hardware hebben we nodig (server, opslag, UPS, eventueel een
tweede internetlijn) en wat raden jullie aan?
2. Welke VPN met 2FA: bijvoorbeeld via de UniFi-gateway op kantoor of iets
anders? Wat werkt het makkelijkst op laptop en telefoon?
3. Een paar dingen moeten van buiten bereikbaar blijven zonder VPN, zoals
Mijn DZT en de offertelinks voor klanten, en de koppelingen die van buiten
binnenkomen (zoals Claude op mijn telefoon). Hoe houden we die veilig
bereikbaar, of kunnen ze ook achter de VPN?
4. Back-up en herstel: hoe snel zijn we weer in de lucht als de server
kapotgaat?
5. Wat kan nog meer van de cloud af, en wat moet blijven (bijvoorbeeld
Google Workspace voor de mail)?

Ik vraag niet om het nu te bouwen. Zet jullie gedachten en een voorstel met
de kosten op een rij, dan bespreken we het als ik terug ben op 5 januari.


## Vervolg: Jona, 21 december 2026, 14:57 (13:57 UTC) (aan Dennie, cc Losseny; bericht `1a298e480020757c`)

- **Wat het is:** Jona zegt toe dat hij en Losseny hun ideeën en een voorstel met kosten op een rij zetten voor de bespreking vanaf 5 januari 2027
- **Gmail:** onderwerp "Re: Alles on-prem, alleen bereikbaar via VPN met 2FA: denk mee", thread-id `1a28f8968a2086df`
- **Bijlagen:** geen
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekening van Jona en het citaat van de mail van Dennie (staat hierboven)

Hoi Dennie,

Losseny en ik zetten onze ideeën en een voorstel met kosten op een rij,
zodat we het vanaf 5 januari kunnen bespreken.
