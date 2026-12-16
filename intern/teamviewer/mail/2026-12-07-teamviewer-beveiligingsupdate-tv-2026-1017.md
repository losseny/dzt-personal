# Intern — Deze week: TeamViewer-beveiligingsupdate bij alle klanten (TV-2026-1017) (7 december 2026)

- **Wat het is:** mail van Dennie aan het team over een kritiek lek in TeamViewer, met per klant een ticket en een vaste
  werkwijze voor het bijwerken.
- **Van / aan / cc:** van Dennie Zaad; aan Mahir Ezmar, Jona van der Kroon en Losseny Diaby; cc Edwin Nieuwenhuyse.
- **Datum en tijd:** maandag 7 december 2026, 21:51 (Nederlandse tijd; in Gmail 20:51 UTC).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Deze week: TeamViewer-beveiligingsupdate bij alle klanten
  (TV-2026-1017)", thread-id `1a25246ad61295d8`.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude, via de Gmail-koppeling, op verzoek van Losseny ("er is een mail over die bug. haal hem
  binnen"), 7 december 2026.
- **Verwant:** [../../../klanten/my-sherpa/net2/verkenning.md](../../../klanten/my-sherpa/net2/verkenning.md) §2g (TeamViewer geblokkeerd op beide NUC's).
  In het portaal: hoofdticket SER-872 en SER-873 tot en met SER-882, alle op "triage" en zonder eigenaar op 7 december 2026.
  **Er is geen ticket voor de MY Sherpa (Yacht Living Solutions).**
- **Waarom het hier staat:** het verklaart *waarschijnlijk* waarom Losseny niet op de NUC's van de MY Sherpa komt, en
  SER-882 (eigen apparaten) geldt voor iedereen.

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; het handtekeningblok is weggelaten.

> Hoi allemaal,
>
> TeamViewer heeft een kritiek beveiligingslek gemeld (bulletin TV-2026-1017, CVE-2026-125690, score 10 van 10). Daarmee kan iemand op afstand code uitvoeren op een apparaat met een oude versie. Er is nog geen misbruik bekend, maar dit moet deze week bij al onze klanten bijgewerkt zijn.
>
> Opgelost in versie 15.84.7 (Windows). Voor oude installaties: 15.64.12 (Windows 7/8), 14.7.48883 of 13.2.36233.
>
> Ik kan er zelf nu niet bij, omdat ik op dit moment geen TeamViewer-toegang heb. Dus ik reken op jullie.
>
> Per klant staat er een ticket in Service (prioriteit hoog), met het hoofdticket SER-872:
> - SER-873 Freire
> - SER-874 Evos
> - SER-875 Sea Huntress
> - SER-876 Treehouse
> - SER-877 EGD
> - SER-878 Putten
> - SER-879 Walrus
> - SER-880 Tata Steel
> - SER-881 Louis Vuitton
> - SER-882 onze eigen laptops en pc's (iedereen werkt zijn eigen TeamViewer bij)
>
> Pak er een op met "Ik pak hem op", dan zien we wie wat doet.
>
> Belangrijk, en altijd in deze volgorde:
> 1. Eerst een tweede ingang regelen en testen, voordat je TeamViewer bijwerkt. Denk aan VPN, RDP via VPN, AnyDesk, de Neryx-box of iemand aan boord of op locatie die kan meekijken. Gaat de update mis, dan zitten we anders buiten. Geen tweede ingang? Dan niet op afstand updaten, maar een moment plannen met iemand ter plaatse.
> 2. Alle apparaten met TeamViewer bij die klant nalopen: servers, clients en werkplekken.
> 3. Bijwerken naar 15.84.7 en daarna opnieuw verbinden om te checken dat het werkt.
> 4. In het ticket zetten welke apparaten, de oude en nieuwe versie en welke tweede ingang je gebruikte.
> 5. Dan het ticket op klaar. Ik stuur daarna de klant een mail dat de update is uitgevoerd.
>
> Let op: TeamViewer laat op oude versies alleen nog verbindingen toe van partners die al eerder verbonden waren. Lukt het jou niet, vraag dan iemand die er eerder op zat.
>
> De lijst komt uit onze documentatie en kan onvolledig zijn. Loop ook de contactlijst van het TeamViewer-supportaccount na. Mist er een klant, maak dan een ticket zoals de andere en zet de TeamViewer-ID in de documentatie van het project.
>
> Vragen? Laat het weten.
>
> Groet,
> Dennie
