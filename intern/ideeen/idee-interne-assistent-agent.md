# Idee: een agent als interne assistent (Hermes Agent, Vraag DZT, Claude)

**Stand:** 12 december 2026. Onderzocht, nog niet aan Dennie voorgelegd. **Opgesteld door:** Claude, op verzoek van Losseny
(*"ja dit staat los van wat we aan het beantwoorden zijn, maar wel belangrijk om vast tellen en als voorstel te doen
voor dennie later. Leg het vast wat we hebben onderzocht"*, 12 december 2026).

**Waarom dit bestand bestaat:** bij het antwoord aan Dennie over de monitoringmeldingen vroeg Losseny of een agent zoals
Hermes Agent dit kon bijhouden; daarna vroeg hij of die agent de interne assistent van DZT kon worden. Losseny wil het later als
voorstel aan Dennie doen.

## 1. Vragen van Losseny (12 december 2026)

- **Gevraagd:** *"zou dit makkelijk opgelost kunnen worden met een agent die dit soort dingen apart bij houd. iets zoals
  hermes agent??"* (over de escalatie van monitoringmeldingen).
- **Gevraagd:** *"dan kunnen we die agent gebruiken als onze interne assistente??"*
- **Gevraagd:** *"is er dus echt geen verschil tussen vraag dzt en hermes naast berichten sturen??"* (Claude had het verschil
  eerst te klein voorgesteld; gecorrigeerd in §3.)

## 2. Wat er gevonden is

**Hermes Agent** (gevonden, Claude, 12 december 2026; website en documentatie van Nous Research, artikelen van derden; niet
getest):

- Open source (MIT-licentie), van Nous Research.
- Voert taken uit met tools; koppelingen via MCP (dus ook met het portaal) en plugins.
- Taken op een vast schema (ingebouwde cron), met de uitkomst naar een kanaal naar keuze.
- Geheugen over sessies heen; maakt zelf skills als hij een lastig probleem heeft opgelost.
- Kanalen: Telegram, Discord, Slack, WhatsApp, Signal, mail, opdrachtregel.
- Model naar keuze (Nous Portal, OpenRouter, OpenAI of een eigen endpoint).
- Zelf hosten; op Windows alleen via WSL2 (experimenteel volgens de documentatie).

**Vraag DZT** (gevonden, Claude, 12 december 2026, in `~/Projects/dzt-portal/CLAUDE.md`, sectie "Vraag DZT" en migratie
1344 van 3 december 2026):

- De assistent voor het team in het zoekvenster van het portaal (Ctrl+K); geen aparte pagina.
- Drie lagen: (1) regels zonder AI: een sleutel (ticket, projectcode, offertenummer) geeft de kaart, daarna Snelantwoorden
  en Beslisbomen uit de kennisbank; (2) de eigen zoekfunctie en de kennisbank; (3) pas op een klik AI, met alleen de
  gevonden artikelen en altijd met het privacyfilter.
- Een regel geldt pas als Dennie hem aanzet; tot dan telt hij alleen in de schaduw. Nooit IP, login of wachtwoord.
- Schakelaar `vraagdzt` staat op "eigenaar" (alleen Dennie). Tien beslisbomen en één snelantwoord staan als concept
  (Ongetest), door het team na te lopen.
- Geen acties, geen geheugen per gebruiker, niets op een vast tijdstip, niets buiten het portaal.

**Claude met de DZT-koppeling** (wat Losseny nu gebruikt): vragen beantwoorden, taken uitvoeren (tickets, notities,
concepten), geplande taken, geheugen en skills (zoals `schrijf-mail`); gehost door Anthropic; teamaccount (mail van
30 november 2026).

## 3. Vergelijking

| | Vraag DZT | Hermes Agent | Claude met de DZT-koppeling |
|---|---|---|---|
| Vragen beantwoorden | ja | ja | ja |
| Taken uitvoeren | nee | ja | ja |
| Op een vast tijdstip | nee | ja | ja (geplande taken) |
| Geheugen en skills | nee | ja | ja |
| Berichten in Slack of WhatsApp | nee | ja | nee, alleen in de app |
| Wie host | het portaal | DZT zelf | Anthropic |
| Voorspelbaar en gecontroleerd | zeer: regels eerst, Dennie keurt | minder: AI beslist zelf | gemiddeld: de gebruiker keurt |

**Conclusie Claude** (12 december 2026, voorstel, geen besluit): Vraag DZT is de vraagbaak in het portaal en staat los van
de rest. De echte vergelijking is Claude met de koppeling tegenover Hermes; die doen grotendeels hetzelfde. Hermes voegt
berichten via Slack of WhatsApp toe en zelf hosten met een model naar keuze. Daar staat tegenover: nog een systeem dat DZT
zelf host, beveiligt en bijhoudt, met toegang tot portaal, mail en chat (zelfde punt als bij de kluis:
[../kluis/onderzoek-bitwarden-en-passbolt.md](../kluis/onderzoek-bitwarden-en-passbolt.md) §3i en het concept over de kluis).

**Over de monitoring** (Claude, 12 december 2026): de escalatie (na 4 uur zonder eigenaar) is een vaste regel en hoort in het
portaal, zoals Dennie dat al doet ("Een regel, geen AI"). Een agent past beter bij werk met denkwerk, zoals de voorbereiding
van de stand-up (het idee van Jona, 4 december 2026).

## 4. Voor het voorstel aan Dennie (later)

- Wat Losseny wil voorstellen: [onbekend]; nog te bepalen met Losseny.
- Vragen die erbij horen: wanneer gaat Vraag DZT aan voor het team? Is er behoefte aan berichten via Slack of WhatsApp? Wie
  zou een eigen agent hosten en beheren?

## Logboek

- **12 december 2026** (Losseny vroeg; Claude schreef): eerste versie, na de vragen bij het antwoord over de monitoring.
