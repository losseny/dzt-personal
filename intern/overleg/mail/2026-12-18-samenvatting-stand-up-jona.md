# Mail: samenvatting stand-up 18 december 2026 (Jona, doorgestuurd door Mahir)

- **Wat het is:** de samenvatting van Jona van de stand-up van 18 december 2026, met per persoon wat er is afgesproken, de toegang van Amine en de afspraken over het portaal en development. Mahir stuurde hem op 21 december 2026 door aan Losseny
- **Van / aan / cc:** doorgestuurd door Mahir Ezmar (mahir@dztechnologies.nl) aan Losseny; geen cc. Origineel: van Jona van der Kroon aan Mahir en Losseny, cc Dennie
- **Datum en tijd:** origineel vrijdag 18 december 2026, 11:35 (10:35 UTC); doorgestuurd maandag 21 december 2026, 10:07 (09:07 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Fwd: Samenvatting stand-up 18 december", thread-id `1a288b8a0bd89307`, message-id `1a297db94f45a45a`
- **Bijlagen:** geen
- **Verwant:** [de overdracht van Dennie, 19 december 2026](2026-12-19-overdracht-21-december-tot-4-januari-dennie.md); [Mahir aan Arne over de schijven van de CCTV-servers bij HVC](../../../klanten/hvc/mail/2026-12-18-schijven-cctv-servers-bevindingen-mahir.md)
- **Vastgelegd door:** Claude, 21 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal mijn mails op"*)
- **Weggelaten:** de handtekening van Jona. Mahir schreef zelf niets boven de doorgestuurde mail

## De mail (letterlijk)

---------- Forwarded message ---------
Van: Jona Van der Kroon <jona@dztechnologies.nl>
Date: vr 18 dec 2026 om 11:35
Subject: Samenvatting stand-up 18 december
To: Mahir Ezmar <mahir@dztechnologies.nl>, Losseny Diaby <
losseny@dztechnologies.nl>
Cc: Dennie Zaad <dennie@dztechnologies.nl>

Hoi allebei,

Hieronder de samenvatting van de stand-up van vanochtend, met per persoon
wat er is afgesproken.

Mahir
- Mailt Arne van HVC. Bij de build in juli is er op server 1 iets misgegaan
met een slot of schijf, waarschijnlijk slot 9. Mahir legt Arne een paar
opties voor om het op te lossen.
- Controleert of MY Seahuntress is geüpdatet en doet de update zelf als dat
niet zo is.
- Stelt voor de updates op woensdagochtend te doen, van 8:30 tot 12:30,
zodat de patches van Patch Tuesday erin zitten. Een kritiek lek wordt
dezelfde dag gepatcht. Hij maakt er een stappenplan bij, inclusief hoe je
achteraf test, en een lijst van de machines per klant, zodat iemand anders
het ook kan uitvoeren.
- Loopt de kleine openstaande tickets van Hans na, ongeveer 6.
- Mailt Dennie over de licentie die overgezet moet worden, omdat er niet
bij staat om welke klant en welke gegevens het gaat.
- Gebruikt zijn development-uren en kijkt of we Udemy-cursussen kunnen
delen, eventueel via een gezamenlijk DZT-account. Dat vragen we aan Dennie.

Jona
- Zet zijn Python-script op GitHub. Het maakt een technisch HTML-rapport
van een systeem, met onder andere de drivers en wat erop draait.
- Stuurt het stappenplan door van de schijfvervanging bij HVC met de
kruislingse failover, zodat het in de kennisbank kan.
- Maakt skills voor de DZT GitHub: een stand-up-skill die je tickets met
context klaarzet en je agenda vult, en een dag-wrap om aan het eind van de
dag afgeronde tickets bij te werken.
- Zoekt uit wat GitHub Business kost, voor branch protection.
- Maakt vandaag een ticket met subtickets voor het intrekken van de toegang
van Amine.

Losseny
- Repareert de back-ups van Neryx en controleert de volle schijf van de
database.
- Controleert of Amine nog beheerder is van de VPN van Neryx. Hij kijkt met
het account van Amine waar hij nog meer toegang tot had, en zet de verlopen
API-key van de agent op zijn lijst.
- Deelt zijn opzet met Markdown en Obsidian, met zijn skills voor mail en
uren.

Toegang Amine
Amine heeft waarschijnlijk nog op meer plekken toegang. Genoemd zijn UniFi
(al omgezet naar het support-account), de VPN, HVC, Putten (SSH),
Tailscale, zijn Mastercard en de API-key van de agent op de server. Jona
zet dit in een ticket, en de klanten mailen we dat ze zijn account moeten
deactiveren.

Portaal en development
Het portaal wordt in C# gebouwd. Losseny zet de structuur en de template op
en geeft Jona stap voor stap meer taken. Later sluit Jona ook bij Neryx
aan. Dennie kan aan het portaal blijven werken, volgens onze conventies en
met een review vóór de merge. We pushen alleen naar develop, na een review.
Losseny merget naar master als we releasen.
