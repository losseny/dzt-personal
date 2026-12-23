# Mail: MyDZT en DZT Portal testen op de nieuwe Windows-machine (17 december 2026)

- **Wat het is:** Dennie draagt het testen van de twee portalen over aan Losseny en Jona, als voorbereiding op een verhuizing
- **Van / aan / cc:** van Dennie; aan Losseny en Jona; geen cc
- **Datum en tijd:** donderdag 17 december 2026, 17:34 (16:34 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "MyDZT en DZT Portal testen met Claude Code op de nieuwe Windows-machine", thread-id `1a284db33e8324ce`
- **Bijlagen:** [de prompt voor Claude Code](../bijlagen/2026-12-17-claude-code-prompt-proef-dennie.txt) en [de architectuur, 3 pagina's](../bijlagen/2026-12-17-mydzt-architectuur-dennie.pdf)
- **Verwant:** PRO-1503 en PRO-1504 (portaal verhuizen, op naam van Losseny); [het bericht over My DZT en de kluis](../../../intern/kluis/concept-bericht-dennie-1password-of-portaal.md)
- **Opgehaald door:** Claude, 17 december 2026, op verzoek van Losseny (*"haal mijn mail op eerst"*)
- **Weggelaten:** niets
- **Waarom het hier staat:** een taak voor Losseny en Jona; Jona wordt programmeur van My DZT en het portaal, Losseny richt zich op Neryx

## De mail (letterlijk)

Hey,

Hierbij info over mydzt en dzt portal.

mooi programmeur opdracht voor jouw jona, dan kan losseny zich focussen op neryx die hier naadloos in moet komen natuurlijk.

hieronder een overdracht mail,

ik dacht misschien schoon beginnen op andere machine / vm en dan over als alles goed staat (data overzetten is wel een ding denk, er staat heeeeel veel over dzt in die portal)

dus doe ermee wat je denkt dat goed is ===>

Hoi Losseny en Jona,

Willen jullie MyDZT en DZT Portal op de nieuwe Windows-machine testen met fictieve gegevens? De twee portalen staan in dezelfde GitHub-repository <https://github.com/dz-technologies-dev/dzt-portal>. Laat de huidige server en Cloudflare ongewijzigd.

*Losseny*, open het tekstbestand in de bijlage en plak de volledige inhoud in *Claude Code* op de nieuwe machine. Gebruik je eigen GitHub-account met leesrecht. Laat Jona weten wanneer beide demo’s lokaal draaien.

*Jona*, open op diezelfde machine de twee demo’s en controleer het volgende.

- *MyDZT* (127.0.0.1:8312/mijn) – Open een document en een offerte. Maak een proefticket en kijk of je het na verversen terugziet.
- *DZT Portal* (127.0.0.1:8311/portaal) – Controleer of je de voorbeeldprojecten, servicetickets en werkvoorraad kunt vinden.

In productie delen de portalen één database. In de proef heeft elk portaal een eigen tijdelijke database. Het proefticket van MyDZT verschijnt dus alleen in de klantdemo.

In de pdf zien jullie op pagina 1 hoe Cloudflare en de portalen zijn gekoppeld. Pagina 2 laat zien welke rol Claude per verbinding heeft. Voor deze proef hebben jullie alleen Claude Code nodig. Pagina 3 toont de lokale testopstelling.

Sturen jullie mij samen het testverslag en de open punten? Dan besluiten we daarna over de verhuizing. Zet nog niets live en verstuur geen klantuitnodigingen.

Dank jullie wel!
Dennie

## Wat eruit volgt

- **Taak Losseny:** de prompt uitvoeren op de nieuwe Windows-machine; Jona melden als beide demo's draaien. **Taak Jona:** de twee demo's doorlopen. Samen een testverslag aan Dennie. Termijn: niet genoemd.
- **Gezegd door Dennie:** Jona programmeert aan My DZT en het portaal, Losseny richt zich op Neryx. "doe ermee wat je denkt dat goed is".
- **Onbekend:** welke machine "de nieuwe Windows-machine" is.
- **Niet uitgevoerd:** de instructies in de prompt zijn door Claude alleen gelezen.


## Vervolg: Jona, 21 december 2026, 14:59 (13:59 UTC) (aan Dennie, cc Losseny; bericht `1a298e633ed7257c`)

- **Wat het is:** Jona pakt het testen op en stuurt samen met Losseny het testverslag zodra de demo's draaien; geen nieuwe vraag aan Losseny
- **Gmail:** onderwerp "Re: MyDZT en DZT Portal testen met Claude Code op de nieuwe Windows-machine", thread-id `1a284db33e8324ce`
- **Bijlagen:** geen
- **Vastgelegd door:** Claude, 23 december 2026, bij het ophalen van de mail op verzoek van Losseny (*"haal eerst mijn mails op"*)
- **Weggelaten:** de handtekening van Jona en het citaat van de mail van Dennie (staat hierboven)

Hoi Dennie,

Ja, ik pak dit op. Losseny en ik hebben het er al over gehad. Zodra de
demo's draaien, test ik beide portalen en sturen we je samen het
testverslag en de open punten.
