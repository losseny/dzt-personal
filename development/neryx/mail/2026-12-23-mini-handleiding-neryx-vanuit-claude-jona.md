# Mail: mini-handleiding "Neryx gebruiken vanuit Claude" (23 december 2026)

- **Wat het is:** Jona legt Mahir uit hoe hij de Neryx-koppeling (MCP) in zijn eigen Claude instelt en gebruikt; Jona stuurde het door aan Losseny
- **Van / aan / cc:** van Jona van der Kroon; aan Mahir Ezmar, cc Dennie Zaad (14:21). Doorgestuurd aan Losseny om 14:21 (13:21 UTC)
- **Datum en tijd:** woensdag 23 december 2026, 14:21
- **Waar het origineel staat:** Gmail, onderwerp "Fwd: Mini-handleiding: Neryx gebruiken vanuit Claude", thread-id `1a2a310ba19e4998`
- **Bijlagen:** geen
- **Verwant:** het testrapport van Jona over de afscherming in de koppeling (23 december 2026); [de aanvulling aan Mahir en Jona](../../../klanten/evos/concept-aanvulling-mahir-koppeling-zonder-afscherming.md); nr 83 in [de prioriteiten](../../../planning/prioriteiten.md)
- **Vastgelegd door:** Claude, 23 december 2026, bij het opnieuw ophalen van de mail
- **Weggelaten:** de handtekening van Jona (twee keer); de Google-omleiding om de URL (alleen de URL zelf staat erin)

## De mail (letterlijk)

Hoi Mahir,

In de stand-up had ik het over de koppeling tussen Neryx en Claude. Daarmee
stel je vanuit je eigen Claude vragen over de Milestone-servers van
klanten. Handig voor je machinelijst, en het werkt ook nu de vragen in
Neryx zelf eruit liggen. Zo stel je hem in.

*Wat je nodig hebt*
Een Neryx-account met de rol admin of technician, en de authenticator-app
die daaraan gekoppeld is. Weet je niet welke rol je hebt of lukt inloggen
niet, vraag het dan aan Losseny.

*Koppelen*

   1. Ga in Claude naar Instellingen > Connectors > Custom connector
   toevoegen.
   2. Vul als naam Neryx in en als URL: https://operator.neryx.io/api/mcp
   Zie je velden voor een OAuth Client ID of Secret, laat die dan leeg.
   3. Klik op Verbinden en log in met je Neryx-gebruikersnaam, je
   wachtwoord en de code uit je authenticator-app.
   4. Zet de connector in je chat aan via het plusmenu.

*Gebruiken*
Stel je vraag in gewone taal en noem de klant erbij. Begin bijvoorbeeld met:

   - "Welke sites staan er in Neryx en wanneer hebben ze zich voor het
   laatst gemeld?"
   - "Welke Windows-versie draait er op de server van Henz en wanneer is de
   laatste update geïnstalleerd?"
   - "Kijk in de Recording Server-log van Henz naar fouten van vandaag."

Je kunt nu bij Henz, Putten, MY Sea Huntress, Harlem (heet daar
superyachttechhub) en office-desktop. KNHS staat er nog niet in. Je komt
alleen op de server waar de Neryx-agent draait, dus niet op de losse
client-pc's.

*Let op*

   - Je werkt op de echte server van de klant. Lezen gebeurt meteen. Bij
   een wijziging laat Claude eerst het exacte commando zien en vraagt om je
   akkoord.
   - Soms ziet Neryx een leescommando ook als wijziging. Dan krijg je
   dezelfde vraag.
   - Vraag geen wachtwoorden op, want alles wat je uitleest komt in je
   Claude-chat te staan.
   - Per site kan er één sessie tegelijk open staan. Ben je klaar, vraag
   Claude dan om de sessie te sluiten, zodat een ander erbij kan.

Kom je er niet uit, dan lopen we het even samen door.
