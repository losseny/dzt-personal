# Roadmap: een assistent in het portaal

> **Status:** opzet met drie agents; besloten dat v2 een koppeling voor agents met rechten per rol krijgt en dat de admin-agent het Kantoor opvolgt; de rest nog te bespreken
> **Bijgewerkt tot:** 21 december 2026

**Hoort bij:** [roadmap.md](roadmap.md).

**Waarom dit bestand bestaat:** Losseny, 21 december 2026: *"Ook had ik ideeen voor hermes en het portaal. Ik wou echt een assistente
bouwen in het portaal die dingen doet, zoals mail organiseren, melden wanneer tickets niet zijn opgepakt, en zelfs in de chats toevoegen
zodat die mee leest met onze gesprekken. Alles bijhoud en alles kan beantwoorden"*.

**Eerder onderzocht:** het idee van een agent als interne assistent (Hermes Agent, Vraag DZT, Claude) staat in
[../../../intern/ideeen/idee-interne-assistent-agent.md](../../../intern/ideeen/idee-interne-assistent-agent.md) (12 december 2026, nog
niet aan Dennie voorgelegd).

## Wat de assistent moet doen

| Taak | Wat Losseny zei | Wat v1 er al van doet (uit de ontleding) |
|---|---|---|
| Mail organiseren | *"mail organiseren"* | De weging van binnengekomen mail, acties en concepten: MLW-01 tot en met MLW-09 in [mail-weging-en-concepten](../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md). |
| Melden als een ticket niet is opgepakt | *"melden wanneer tickets niet zijn opgepakt"* | Het rooster en Nog niet opgepakt (SVC-41), de escalatieronde (SVC-42), een mail bij trap 3 (SVC-43) en de ochtendbundel van Triage (SVC-44) in [service](../v1/modules/werk/service/service.md). |
| Meelezen in de chats | *"zelfs in de chats toevoegen zodat die mee leest met onze gesprekken"* | Claude leest een koppelbare groep (CHT-16, achter de flag `chat.koppeling`, die uit staat) in [chat-en-teambord](../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md). |
| Alles bijhouden en alles kunnen beantwoorden | *"Alles bijhoud en alles kan beantwoorden"* | Vraag DZT en de koppelingen met Claude in [assistent-en-gesprek](../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md); het Kantoor met Chief en de AI-medewerkers in [kantoor-motor](../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md). |

In v1 zijn dit losse onderdelen in verschillende modules; er is niet één assistent die ze samen doet.

## Opzet: drie agents (wens Losseny)

Gezegd door Losseny, 21 december 2026: *"nee de agent software hermes"* (Hermes is de agent Hermes Agent van Nous Research) en
*"ja das het doel. Misschien 3 agents. Een als administrator die de twee leid. Dan heb je een voor de team waar en een voor de klanten.
En de twee hebben iets minder dingen die ze mogen delen. en de admin agent die bevat alles maar is dan alleen voor dennie en mij ofzo
iets"*.

| Agent | Voor wie | Ziet | Leest mee in de chat |
|---|---|---|---|
| Admin | Dennie en Losseny | alles; leidt de twee andere | ja (*"admin agen wel"*) |
| Team | het team | minder dan de admin | alleen in gekozen gesprekken (*"de team agent op gekozen gesprekken"*) |
| Klant | klanten, in Mijn DZT | minder dan de admin | nee (*"die voor de klant helelmaal niet"*) |

Wat een agent zelf mag doen en waarvoor eerst een Ja nodig is: later te bepalen (Losseny, 21 december 2026: *"Dat moeten we later nog
bepalen"*).

## Advies van Claude (voorstel, geen besluit)

Losseny vroeg op 21 december 2026: *"wat vind je hiervan of is het bter om te blijven bij wat we nu al hebben? leten we dit goed
bespreken"*. Voorstel Claude, 21 december 2026:

1. **De drie agents als drie toegangsniveaus.** De kern van de opzet is wie wat mag zien. Dat sluit aan bij de knelpunten van v1:
   73 gaan over rechten, toegang en privacy en 22 over de eigenaar als enige uitgangspunt ([knelpunten-v1/themas.md](knelpunten-v1/themas.md)).
   Of het drie losse agents zijn of één agent met drie rollen, is een technische keuze die later kan.
2. **Blijven bij wat er nu is, is geen goede uitgangspositie.** V1 heeft al vier losse assistent-onderdelen naast elkaar: Vraag DZT van
   oktober, het nieuwe Vraag DZT, het Kantoor met Chief en de assistent-API voor DZT OS. Dat is zelf een voorbeeld van het grootste
   thema in de knelpunten: twee of meer wegen voor hetzelfde.
3. **Eerst het portaal klaar maken voor een agent, dan pas de agent kiezen.** Elke agent (Hermes, Claude of iets anders) werkt via de
   koppeling met het portaal. Als v2 die koppeling met rechten per rol goed regelt, kan de keuze voor de agent later en is ze te
   vervangen. Dezelfde koppeling dient ook Neryx.
4. **Vaste regels in het portaal, denkwerk bij de agent.** Melden dat een ticket niet is opgepakt is een vaste regel; dat doet v1 al
   zonder AI (SVC-41 tot en met SVC-43), en zo wil Dennie het (*"Een regel, geen AI"*, in het eerdere onderzoek). Mail ordenen, vragen
   beantwoorden en samenvatten past bij een agent.
5. **De volgorde naar risico.** De admin-agent heeft de kleinste groep gebruikers en lijkt op het Kantoor van nu. De klant-agent heeft
   het grootste risico: tekst van klanten komt in de agent en gegevens van de ene klant mogen nooit bij een andere komen. Die past het
   best als laatste.
6. **Hermes zelf hosten kost beheer.** Het eerdere onderzoek noemt dat al: nog een systeem dat DZT zelf host, beveiligt en bijhoudt, met
   toegang tot portaal, mail en chat ([idee-interne-assistent-agent.md](../../../intern/ideeen/idee-interne-assistent-agent.md) §3). Met de
   overstap naar de cloud (nog niet bepaald, [doel.md](doel.md)) verandert dat mogelijk.

## Besluiten

| Datum | Besluit | Wie |
|---|---|---|
| 21 december 2026 | V2 krijgt een koppeling voor agents met rechten per rol (advies punt 3) | Losseny (*"oke"*) |
| 21 december 2026 | De admin-agent is de opvolger van het Kantoor met Chief | Losseny (*"admin-agent als opvolger van het Kantoor met Chief"*) |

### Wat het Kantoor met Chief in v1 doet

Uit de ontleding, module [kantoor-motor](../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md), alleen voor de
eigenaar, in Command (`#kantoor`). Losseny vroeg op 21 december 2026: *"wat doet de kantoor met chief nu dan??"*

- **Aan:** de bureaus van zeven AI-medewerkers vol meldingen uit de bronnen van het portaal (KTM-02); de briefing, de opener, snelle
  antwoorden uit code en vaste werkwoorden van Chief op Vandaag (KTM-03, KTM-21 tot en met KTM-23, KTM-26); acties op tickets, mail,
  ketens, deals en Open, die pas na Ja van de eigenaar worden uitgevoerd (KTM-15, KTM-31 tot en met KTM-35); Chief zet werk uit bij het
  team, zonder Ja (KTM-16); LinkedIn-leads (KTM-41 tot en met KTM-43).
- **Uit (flag `kantoor.motor` en andere op false):** de motor die het model laat antwoorden in de gesprekken met de medewerkers
  (KTM-36), berichten aan een medewerker en de groepschat (KTM-10, KTM-11), de Board (KTM-18), Zoek uit (KTM-20), actiepunten uit
  meetingnotities (KTM-30), de meldingen bij een nieuwe vraag of nieuw ticket (KTM-37) en de tips van de Strategy board (KTM-44,
  KTM-45).
- Het deel dat het meest op een agent lijkt (het model laten antwoorden en voorstellen doen) staat dus uit; wat aan staat, werkt
  grotendeels met vaste regels en knoppen.

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Is "Hermes" hier de naam van de assistent, of de agent Hermes Agent van Nous Research uit het eerdere onderzoek? | Losseny | De agent Hermes Agent (21 december 2026) |
| 2 | Wie gebruikt de assistent: alleen het team, of ook de klant in Mijn DZT? | Losseny | Allebei, met misschien drie agents; zie "Opzet" (21 december 2026) |
| 3 | Wat mag de assistent zelf doen en waarvoor is eerst een Ja nodig? In v1 voert het Kantoor een actie pas uit na Ja van de eigenaar. | Losseny | Later te bepalen (21 december 2026) |
| 4 | Meelezen in de chats: in alle gesprekken, of alleen in groepen die daarvoor worden aangezet (zoals CHT-16 in v1)? | Losseny | Admin wel; team alleen in gekozen gesprekken; klant niet (21 december 2026) |
| 5 | Drie losse agents of één agent met drie rollen? | Losseny | Later (Losseny, 21 december 2026: *"kan later toch"*). Wat nu wel vast moet: de grens tussen admin, team en klant in de koppeling (advies Claude) |
| 6 | Neemt v2 een koppeling voor agents met rechten per rol op als onderdeel van het portaal (advies punt 3)? | Losseny | Ja (besluit Losseny, 21 december 2026: *"oke"*) |

## Logboek

- **21 december 2026** (Losseny noemde de wens; Claude schreef): eerste versie met wat v1 er al van doet.
- **21 december 2026** (Losseny antwoordde en vroeg om een mening; Claude schreef): de opzet met drie agents en het advies van Claude.
- **21 december 2026** (besluiten Losseny; Claude schreef): de koppeling voor agents, de admin-agent als opvolger van het Kantoor en wat het Kantoor in v1 doet.
