# Harlem Building — Harlem Building: fob van Ivor Sweeney op het Vanderbilt-alarm (werkinstructie voor morgen) (2 december 2026)

- **Wat het is:** mail van Dennie Zaad aan Jakub Wieczorek met de opdracht en een uitgebreide werkinstructie om de fob van Ivor Sweeney toe te voegen aan het Vanderbilt SPC-alarmpaneel van Harlem Building. Losseny en Mahir staan in de cc als achtervang.
- **Van / aan / cc:** van Dennie Zaad; aan Jakub Wieczorek; cc Losseny Diaby, Mahir Ezmar en Jona Van der Kroon.
- **Datum en tijd:** woensdag 2 december 2026, 07:15 (Nederlandse tijd; in Gmail 06:15 UTC). "Morgen" in de mail is dus donderdag 3 december 2026.
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Harlem Building: fob van Ivor Sweeney op het Vanderbilt-alarm (werkinstructie voor morgen)", thread-id `1a2356498f4ae5df`.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026.
- **Verwante bestanden:** [2026-12-01-fob-ivor-sweeney-vanderbilt-werkinstructie-losseny.md](2026-12-01-fob-ivor-sweeney-vanderbilt-werkinstructie-losseny.md) (dezelfde klus, een avond eerder aan Losseny gevraagd), [2026-12-01-keyfob-aanmelden-op-alarmpaneel-mbv.md](2026-12-01-keyfob-aanmelden-op-alarmpaneel-mbv.md) (mail van Mahir aan MBV), [2026-11-30-fob-nigel-sherlock.md](2026-11-30-fob-nigel-sherlock.md) (de mailwisseling met de klant), [../harlem.md](../harlem.md).

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; de woorden zijn niet gewijzigd. De mail bevat geen wachtwoord (dat gaat volgens de tekst niet per mail). De handtekening staat in het origineel twee keer onderaan.

> Hoi Jakub,
>
> Morgen wil ik graag dat jij deze supportcase oppakt voor Harlem Building (klant Nigel Sherlock, Hulswitweg 97, Haarlem). Losseny en Mahir staan in de cc als achtervang. Het is een mooie, overzichtelijke klus: het meeste doe je op afstand, en aan de kant van de klant hoeft alleen Ivor een paar keer zijn fob voor het bedienpaneel te houden.
>
> EERST: DE PC IN DE MEETINGROOM KLAARZETTEN
> Je werkt morgen vanaf de pc in de meetingroom op kantoor. Daar zet ik TeamViewer met mijn account op, zodat je vanaf die pc bij Harlem Building kunt.
> 1. Log in op de pc in de meetingroom.
> 2. Installeer TeamViewer (of start TeamViewer QuickSupport) via teamviewer.com.
> 3. Stuur me de ID en het wachtwoord via de app, niet per mail.
> 4. Ik maak verbinding, koppel de pc aan mijn account en zet de verbinding naar Harlem klaar. Ik laat je via de app weten als het klaar is.
> Let op: op die pc werk je dan onder mijn TeamViewer-account. Gebruik het alleen voor deze klus en verbind nergens anders mee. Na afloop log ik uit.
>
> WAT ER AAN DE HAND IS
> Ivor Sweeney (huurder, gebruikt het pand bijna dagelijks) heeft een nieuwe fob. Op de deuren werkt hij sinds 1 december: die zitten in Paxton Net2, en daar staat de fob goed. Het alarm is een apart systeem: een Vanderbilt SPC-paneel, onderhouden door MBV. Daar staat Ivor nog niet als gebruiker in, dus het bedienpaneel zegt "access denied". Een fob in Net2 zetten geeft dus geen toegang tot het alarm. In het alarm moet hij een eigen gebruiker krijgen, en de fob moet aan die gebruiker gekoppeld worden.
>
> Waarom één fob voor allebei kan werken: de Paxton-lezers in dit pand zijn multiformat-lezers die MIFARE lezen, en volgens Björn van MBV kan het Vanderbilt-bedienpaneel MIFARE-tags ook inlezen.
>
> DE SYSTEMEN (alles in het netwerk 10.10.100.x)
> - Vanderbilt SPC-alarmpaneel (voordeur): 10.10.100.220, webinterface via https://10.10.100.220 (lukt dat niet, probeer http://)
> - Milestone-server: 10.10.100.10
> - Client-pc: 10.10.100.11
> - Router (Ubiquiti): 10.10.100.254
> - Switch H-Building-CCTVSW01 (Netgear): 10.10.100.6
> - Paxton Net2-deurcontrollers: 10.10.100.201 tot en met 10.10.100.206
> - Paxton-intercom (entree): 10.10.100.210
>
> WAAR JE DE GEGEVENS VINDT
> - In het portaal: project Harlem Building, tab Documentatie (/projecten/#doc/15). Daar staan alle apparaten met IP-adres.
> - Het Drive-document "Harlem Building Camera Documentation", tabblad "Building IP Details" (de link staat in de documentatie). Let op: de andere tabbladen horen bij een andere installatie.
> - Inloggen op het alarm: gebruiker DZ. Het wachtwoord krijg je van mij, niet per mail.
> - Op afstand in het netwerk: via TeamViewer op de pc in de meetingroom (zie hierboven). Daarvandaan open je de webinterface van het alarm.
>
> VOORDAT JE BEGINT
> 1. Kijk of MBV al gereageerd heeft op de mail van Mahir van 1 december ("Keyfob aanmelden op alarmpaneel"). Hebben zij het al gedaan, dan hoef je alleen nog te testen (stap 8).
> 2. Bel of app Ivor en spreek een moment af dat hij bij het bedienpaneel staat. Hij spreekt Engels.
> 3. Zorg dat je het wachtwoord hebt en test of je via TeamViewer vanaf de meetingroom-pc https://10.10.100.220 kunt openen.
>
> WERKINSTRUCTIE (volgens de handleiding van Vanderbilt SPC, hoofdstuk 15.8.1, en de uitleg van MBV)
> 1. Open in de browser https://10.10.100.220. Krijg je een beveiligingsmelding over het certificaat, kies dan doorgaan.
> 2. Log in met User ID: DZ en het wachtwoord (PIN).
> 3. Ga naar Users > Users. Je ziet de lijst met gebruikers. Open eerst Nigel (Edit) en kijk welk User Profile hij heeft. Verander niets aan Nigel.
> 4. Ga terug en klik op Add User. Kies een vrij User ID. User Name: Ivor Sweeney (maximaal 16 tekens).
> 5. Kies bij het profiel hetzelfde User Profile als Nigel, zodat Ivor dezelfde gebieden mag in- en uitschakelen. Bij de PIN: alleen als Nigel dat wil, anders 0 (geen PIN). Sla op.
> 6. Laat Ivor nu zijn fob vlak voor het bedienpaneel van het alarm houden (binnen ongeveer 1 cm van het leesvlak). Het paneel kent de fob nog niet en onthoudt hem als onbekend apparaat.
> 7. Open meteen daarna Ivor Sweeney in Users > Users. In het onderdeel voor de fob (Pace of Access Control, afhankelijk van de software ook wel "Tag" genoemd) staat nu een knop Unknown (MBV noemde het "ONBEKENDE TAG"). Klik erop, je ziet de lijst met onbekende apparaten. Klik bij de laatst aangeboden fob op Add en sla op.
> 8. Test: laat Ivor met zijn fob het alarm uitschakelen en weer inschakelen op het bedienpaneel. Lukt dat, dan is het klaar.
>
> LET OP
> - Doe stap 6 en 7 direct na elkaar, zodat de laatst aangeboden fob echt die van Ivor is.
> - Verander niets anders: geen zones, gebieden, profielen of instellingen van andere gebruikers. Je voegt alleen een gebruiker toe.
> - Laat het paneel niet in een storing of in engineer-modus achter. Krijg je een melding die je niet begrijpt, stop dan en bel Losseny of mij.
> - Ziet het paneel de fob helemaal niet (geen Unknown-knop), dan leest het bedienpaneel deze fob waarschijnlijk niet. Meld dat bij mij en bij MBV; dan zoeken we het samen uit.
> - Kom je er niet uit, dan kan MBV op afstand helpen, maar dat moet ingepland worden.
>
> VRAGEN
> Vragen kun je me via de app stellen. Ik geef morgen training, dus ik kan niet altijd meteen antwoorden. Wacht je op mij en kun je niet verder, vraag het dan aan Losseny of Mahir. Twijfel je bij het alarmpaneel, doe dan liever niets en wacht op antwoord.
>
> CONTACTPERSONEN
> - Ivor Sweeney (gebruiker van de fob, Engelstalig): +31 6 85 37 18 14, ivor.s@lifestyletech.ie
> - Nigel Sherlock (eigenaar, Engelstalig): +31 6 15 52 20 11, nigel@nigelsherlock.com
> - MBV servicedesk (alarminstallateur): 085 500 44 00, servicedesk@mbv.nl
> - Björn Voorwinden (MBV): +31 6 55 87 54 50, bjorn@mbv.nl
> - Losseny (achtervang): losseny@dztechnologies.nl
> - Mahir (heeft MBV en de klant al gemaild): +31 6 18 95 65 51
> - Ik: +31 6 21 42 24 46
>
> DAARNA
> - Laat Ivor en Nigel in het Engels weten dat het werkt, en zet Mahir en mij in de cc.
> - Schrijf je uren op het ticket in Service.
> - Schrijf de stappen die echt werkten in het Engels op voor de kennisbank. Nigel wil fobs later zelf kunnen toevoegen, dus deze instructie gebruiken we straks voor hem.
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- **Taak aan een ander (Jakub); Losseny staat alleen in de cc, als achtervang.** Letterlijk: "Morgen wil ik graag dat jij deze supportcase oppakt voor Harlem Building" en "Losseny en Mahir staan in de cc als achtervang."
- Wat Jakub moet doen, op donderdag 3 december 2026: Ivor Sweeney als gebruiker toevoegen op het Vanderbilt SPC-paneel, zijn fob koppelen, testen, daarna de klant in het Engels berichten, uren schrijven en de werkende stappen in het Engels voor de kennisbank opschrijven.
- Wat van Losseny verwacht wordt: bereikbaar zijn voor vragen. Letterlijk: "Krijg je een melding die je niet begrijpt, stop dan en bel Losseny of mij." en "Wacht je op mij en kun je niet verder, vraag het dan aan Losseny of Mahir."
- **Verhouding tot de mail van 1 december 2026 aan Losseny:** die vroeg Losseny om dezelfde klus "morgen" (2 december) op te pakken. Deze latere mail geeft de klus aan Jakub voor 3 december. Dat de opdracht aan Losseny daarmee vervalt, staat nergens uitdrukkelijk.
- **Deadline:** "Morgen" (3 december 2026). **Ticketnummer:** staat niet in de mail (wel "het ticket in Service" en project Harlem Building, documentatie `/projecten/#doc/15`).
- **Namen:** klant Nigel Sherlock (eigenaar), Ivor Sweeney (huurder, gebruiker van de fob), MBV (alarminstallateur; Björn Voorwinden), Jakub (uitvoerder), Losseny en Mahir (achtervang), Dennie (opdrachtgever; geeft op 3 december training).
- Of de klus op 3 december is uitgevoerd, staat niet in deze mail.
