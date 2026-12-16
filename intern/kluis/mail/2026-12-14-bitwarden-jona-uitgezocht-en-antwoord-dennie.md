# Bitwarden-voorstel: wat Jona uitzocht, en het antwoord van Dennie (14 december 2026)

- **Wat het is:** twee berichten: Jona antwoordt Dennie en Losseny op hun reacties op het Bitwarden-voorstel (wat hij nakeek, twee vragen aan Dennie); Dennie antwoordt in de tekst van Jona
- **Van / aan / cc:** 1) van Jona aan Dennie en Losseny, geen cc; 2) van Dennie aan Jona, cc Losseny
- **Datum en tijd:** maandag 14 december 2026: 1) 15:48 (14:48 UTC); 2) 16:17 (15:17 UTC)
- **Waar het origineel staat:** Gmail, onderwerp "Re: Concept voorstel Bitwarden self-hosted (test DZT-portaalkoppeling)", thread-id `1a2750672afa7933` (een nieuwe draad, los van de eerdere draad `1a241b54276a17c7`); berichten `1a2750672afa7933` en `1a275214d94eaf4c`
- **Bijlagen:** bij het bericht van Dennie twee afbeeldingen (image.png), niet geopend; ze staan bij vraag 2 (het 1Password-abonnement), dus *waarschijnlijk* schermafdrukken van de billing. Inhoud: [onbekend]
- **Verwant:** [2026-12-04-concept-voorstel-bitwarden-self-hosted.md](2026-12-04-concept-voorstel-bitwarden-self-hosted.md); de mail van Losseny over de kluis: [../concept-mail-kluis.md](../concept-mail-kluis.md)
- **Opgehaald door:** Claude, op verzoek van Losseny (*"haal mijn mails binnen van deze week"*), 15 december 2026
- **Waarom het hier staat:** het besluit van Dennie over de kluis raakt het voorstel van Losseny (mail over de kluis, 12 december 2026): cloud in de EU, geen self-hosting als uitgangspunt

## De mail (letterlijk)

### 1. Jona, 15:48

Hoi Dennie en Losseny,

Dank voor jullie reacties. Ik neem alles mee in de definitieve versie. Het
plan van aanpak wordt daarna een apart document, op basis van het besluit.
Eerst een paar dingen die ik heb uitgezocht, en twee vragen.

Wat ik heb nagekeken

- Secrets Manager kan wel zelf gehost worden, maar alleen met Bitwarden
Enterprise, naast een eigen Bitwarden-server (bron: Bitwarden Secrets
Manager FAQ).
- Bitwarden is sinds maart 2025 ISO 27001:2022-gecertificeerd. Dat geldt
voor Bitwarden zelf en hun cloud. Hosten we zelf, dan valt onze server
onder ons eigen ISO-beheer.
- Het eventlog legt vast wie een wachtwoord bekeek of kopieerde. Bitwarden
schrijft er wel bij dat die logs op gegevens van de client steunen en niet
voor elke audit volstaan. Goed om te weten voor ISO.
- Dat Secrets Manager vorige waarden bewaart, staat in de API van
Bitwarden, maar niet in de handleiding. Hoeveel versies er bewaard blijven,
vraag ik na bij Bitwarden.
- 1Password kan het portaal en Neryx ook geheimen geven, via service
accounts. Die zijn gratis, met limieten per uur en per dag. Het grote
verschil is dat 1Password niet zelf gehost kan worden en Bitwarden wel.
- De Hyper-V-host draait nog op een evaluatielicentie van Windows Server.
Na afloop daarvan sluit Windows elk uur af, en een evaluatieversie is niet
bedoeld voor commercieel gebruik. Een Bitwarden-VM op die host vraagt dus
eerst een volwaardige licentie.

Twee vragen aan Dennie

1. Moeten de gegevens bij DZT zelf blijven, bijvoorbeeld omdat een klant of
tender dat eist? Zo ja, dan wordt het Bitwarden Enterprise zelf gehost. Zo
nee, dan vergelijk ik vooral cloudopties: bij 1Password blijven, of
Bitwarden in de EU-regio.
2. Welk 1Password-abonnement hebben we nu, voor hoeveel gebruikers, wat
kost het per jaar en wanneer verlengt het? In Notion en mijn mail kon ik
dat niet vinden. Je ziet het in de 1Password-beheeromgeving onder billing.

Met die twee antwoorden maak ik de vergelijking af, met de back-upopties
(HAWC-client, cloud of NAS) erbij.

[Handtekening weggelaten.]

### 2. Dennie, 16:17 (antwoord in de tekst van Jona)

Hey,

[Handtekening weggelaten. Dennie antwoordt in de geciteerde mail van Jona; hieronder alleen de vragen van Jona (verkort aangeduid) en het antwoord van Dennie, letterlijk.]

> [Vraag 1 van Jona: moeten de gegevens bij DZT zelf blijven?]

*D:* ISO 27001 en NIS2 verplichten ons niet tot self-hosting. Een
cloudoplossing is toegestaan, mits we de beveiliging, leveranciersrisico's,
toegangscontrole en continuïteit aantoonbaar hebben geborgd.

Voor DZT wil ik Europese dataopslag, zero-knowledge-encryptie, verplichte
MFA, auditlogging en gescheiden klantkluizen als uitgangspunt hanteren.

Vergelijk daarom 1Password Business EU en Bitwarden Enterprise EU. Neem
self-hosting als afzonderlijke optie mee voor klanten of tenders die
expliciet aanvullende eisen stellen.

> [Vraag 2 van Jona: welk 1Password-abonnement hebben we nu?]

[image: image.png]

[image: image.png]

[Geen tekst bij vraag 2; alleen twee afbeeldingen.]
