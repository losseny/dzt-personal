# Harlem Building — Harlem Building: fob van Ivor Sweeney toevoegen aan het Vanderbilt-alarm (werkinstructie) (1 december 2026)

- **Wat het is:** mail van Dennie Zaad aan Losseny met de opdracht en een werkinstructie om de fob van Ivor Sweeney toe te voegen aan het Vanderbilt SPC-alarmpaneel van Harlem Building.
- **Van / aan / cc:** van Dennie Zaad; aan Dennie Zaad zelf, Losseny Diaby en Mahir Ezmar (alle drie in Aan); geen cc. De aanhef is "Hoi Losseny".
- **Datum en tijd:** dinsdag 1 december 2026, 19:17 (Nederlandse tijd; in Gmail 18:17 UTC). "Morgen" in de mail is dus woensdag 2 december 2026.
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Harlem Building: fob van Ivor Sweeney toevoegen aan het Vanderbilt-alarm (werkinstructie)", thread-id `1a232d34f9f1b838`. In Gmail nog ongelezen op 4 december 2026.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026.
- **Verwante bestanden:** [2026-12-02-fob-ivor-sweeney-vanderbilt-werkinstructie-jakub.md](2026-12-02-fob-ivor-sweeney-vanderbilt-werkinstructie-jakub.md) (de latere, uitgebreidere versie aan Jakub), [2026-12-01-keyfob-aanmelden-op-alarmpaneel-mbv.md](2026-12-01-keyfob-aanmelden-op-alarmpaneel-mbv.md), [2026-11-30-fob-nigel-sherlock.md](2026-11-30-fob-nigel-sherlock.md), [../harlem.md](../harlem.md).

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; de woorden zijn niet gewijzigd. De Google-omleidingslink in stap 1 is teruggebracht tot het doeladres. Het fobnummer is weggelaten (toegangsmiddel); het staat in het origineel. De mail bevat geen wachtwoord.

> Hoi Losseny,
>
> Morgen graag dit oppakken voor Harlem Building (Nigel Sherlock). Ivor Sweeney heeft een nieuwe fob. Op de Paxton-deuren werkt hij al, maar het alarmpaneel (Vanderbilt SPC, onderhoud door MBV) geeft nog "access denied". De fob staat nog niet als gebruiker in het alarm. Mahir heeft vandaag ook MBV gevraagd; kijk eerst of zij al gereageerd of het al gedaan hebben.
>
> Gegevens
> - Gebruiker: Ivor Sweeney
> - Fobnummer (Paxton): [geheim weggelaten]
> - Paneel: Vanderbilt SPC, webinterface op 10.10.100.220
> - Login: gebruiker DZ. Het wachtwoord heeft Björn van MBV apart gestuurd; vraag het aan Dennie, niet per mail.
>
> Werkinstructie (volgens MBV, februari 2026)
> 1. Zorg dat je in het netwerk van Harlem Building zit (op locatie of via de externe toegang) en open in de browser https://10.10.100.220 (lukt dat niet: http://).
> 2. Log in met gebruiker DZ.
> 3. Ga naar het menu Gebruikers en voeg een nieuwe gebruiker toe: naam Ivor Sweeney. Geef hem het recht om het alarm in en uit te schakelen voor de gebieden waar hij moet kunnen komen (neem hetzelfde profiel als een bestaande gebruiker die dat al kan, bijvoorbeeld Nigel). Opslaan.
> 4. Laat Ivor (of iemand met zijn fob) de fob voor het codebedienpaneel van het alarm houden. Het paneel leest hem dan als onbekende tag.
> 5. Ga terug naar Gebruikers, open Ivor Sweeney, en kijk onder het kopje TAG. Daar staat ONBEKENDE TAG.
> 6. Klik erop: je ziet de laatst aangeboden tag. Voeg die toe aan Ivor en sla op.
> 7. Test: laat Ivor met zijn fob het alarm uit- en weer inschakelen op het bedienpaneel. Lukt dat, dan is het klaar.
>
> Let op
> - Doe stap 4 en 5 direct na elkaar, zodat de laatst aangeboden tag echt die van Ivor is.
> - Leest het bedienpaneel de fob helemaal niet (geen onbekende tag), dan is het waarschijnlijk geen MIFARE-fob. Volgens Björn werkt één fob voor deuren en alarm alleen met MIFARE (via de multiformat-lezers van Paxton). Meld dat dan bij Dennie en MBV.
> - Lukt het niet, dan kan MBV op afstand helpen; dat moet wel ingepland worden (servicedesk@mbv.nl, 085 500 44 00).
>
> Daarna
> - Laat Nigel en Ivor weten dat het werkt.
> - Nigel wil fobs ook zelf kunnen programmeren en vraagt om de instructies die Amine zou sturen. Die stuurt Dennie zelf; zet de stappen hierboven na de test in het Engels in de kennisbank, dan kunnen we ze hergebruiken.
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- **Taak direct aan Losseny; Losseny is geadresseerde (Aan)** en wordt in de aanhef aangesproken. Mahir en Dennie zelf staan ook in Aan.
- Gevraagd, letterlijk: "Morgen graag dit oppakken voor Harlem Building (Nigel Sherlock)." Dat is woensdag 2 december 2026.
- De stappen: eerst nagaan of MBV al gereageerd of het al gedaan heeft; anders Ivor Sweeney als gebruiker toevoegen op het Vanderbilt SPC-paneel, de fob koppelen en testen; daarna "Laat Nigel en Ivor weten dat het werkt" en "zet de stappen hierboven na de test in het Engels in de kennisbank".
- Wat Dennie zelf doet: de instructies aan Nigel sturen ("Die stuurt Dennie zelf"). Het wachtwoord moet Losseny aan Dennie vragen, niet per mail.
- **Verhouding tot de mail van 2 december 2026:** de ochtend erna (2 december 2026, 07:15) gaf Dennie dezelfde klus aan Jakub voor 3 december, met Losseny als achtervang. Dat de opdracht aan Losseny daarmee vervalt, staat nergens uitdrukkelijk.
- **Ticket- of projectnummers:** staan niet in de mail. **Namen:** klant Nigel Sherlock, Ivor Sweeney, MBV (Björn), Mahir, Amine (zou eerder instructies sturen).
