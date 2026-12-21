# Roadmap: een assistent in het portaal

> **Status:** wens van Losseny; nog niet besproken of uitgewerkt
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

## Open

| # | Vraag | Aan wie | Antwoord |
|---|---|---|---|
| 1 | Is "Hermes" hier de naam van de assistent, of de agent Hermes Agent van Nous Research uit het eerdere onderzoek? | Losseny | |
| 2 | Wie gebruikt de assistent: alleen het team, of ook de klant in Mijn DZT? | Losseny | |
| 3 | Wat mag de assistent zelf doen en waarvoor is eerst een Ja nodig? In v1 voert het Kantoor een actie pas uit na Ja van de eigenaar. | Losseny | |
| 4 | Meelezen in de chats: in alle gesprekken, of alleen in groepen die daarvoor worden aangezet (zoals CHT-16 in v1)? | Losseny | |

## Logboek

- **21 december 2026** (Losseny noemde de wens; Claude schreef): eerste versie met wat v1 er al van doet.
