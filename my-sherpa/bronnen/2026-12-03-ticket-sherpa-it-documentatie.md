# Bron B26 — Twee ticketopmerkingen over de IT-documentatie van de MY Sherpa (MY 815) voor de Net2-klus

- **Wat:** twee opmerkingen aan Losseny in een ticket over de Paxton Net2-klus op de MY Sherpa. Ze vatten de
  "IT-Documentation V5.0" van het schip samen (MY 815 = M/Y Sherpa), die Dennie gedeeld heeft. Letterlijk overgenomen zoals
  Losseny ze doorgaf.
- **Afzender:** [onbekend]. De schrijver noemt Dennie in de derde persoon, dus *waarschijnlijk* niet Dennie zelf.
  **Aan:** Losseny.
- **Aangeleverd door:** Losseny, op 3 december 2026, in een sessie met Claude Code ("nog wat context voor sherpa").
- **Datum van het origineel:** [onbekend] (uiterlijk 3 december 2026).
- **Waar het origineel staat:** een ticket in een ticketsysteem; welk systeem en welk ticketnummer: [onbekend]. Het
  onderliggende document "IT-Documentation V5.0" is niet aangeleverd en staat niet in deze repo.
- **Geheimen:** de wachtwoorden staan volgens de schrijver bewust niet in het ticket, maar in het documentatiebestand bij
  Dennie. Ze horen ook niet in deze repo (CLAUDE.md §6).
- **Waarom het hier staat:** bron van de netwerkgegevens en de controlelijst in
  [../internal/clients/my-sherpa.md](../my-sherpa.md).

De tekst hieronder is ongewijzigd.

---

@Losseny Dennie heeft de IT-documentatie van het schip gedeeld (IT-Documentation V5.0, MY 815 = M/Y Sherpa). Wachtwoorden zet ik bewust niet in dit ticket: die staan in het bestand, vraag het bij Dennie op.

Wat voor deze klus telt:

Netwerk: CCTV en security op VLAN 33 (10.1.33.0/24, gateway 10.1.33.254).
Paxton-server nu: er staat al een NUC "MY815-Paxton001" op 10.1.33.80 (switchpoort 1/0/42 op MY815_CCTV_ASW001, "LAN NUC Paxton"), met een Net2-login. Vraag de boot dus eerst: is de gekochte NUC een vervanger van deze, of komt er een tweede bij? En moet de bestaande Net2-database mee (back-up maken vóór je begint)?
Net2-controllers: LD Crew Entrance 10.1.33.85 (poort 1/0/45) en MD Crew Entrance 10.1.33.86 (poort 1/0/47). Volgens de lijst is er ook een controller MEC, maar zonder IP-adres; check of die bestaat.
Deurintercom: Axis P8221 op 10.1.33.95; de deurtelefoon staat op DHCP.
Switches: Cisco 2960-X, MY815_CCTV_ASW001 (48 poorten) en ASW002 (24 poorten). Een vrij IP-adres voor de nieuwe NUC moet in VLAN 33 komen; .80 is nu in gebruik.
Tip voor remote: de CCTV-NUC's (10.1.33.70 tot .72) en de Milestone-server (10.1.33.15) zitten in hetzelfde VLAN, dus een sessie op een van die machines kan ook als springplank dienen.
@Losseny Let op: Mathew (Yacht Living Solutions) kan niet bevestigen dat de IT-documentatie nog klopt. Ze hebben de afgelopen jaren weinig aan dit schip gedaan. Gebruik de gegevens uit de vorige opmerking dus als startpunt, niet als waarheid.

Controleer eerst zelf, voordat je installeert:

Bestaat de Paxton-NUC op 10.1.33.80 nog, en draait daar Net2 (welke versie)?
Zijn de controllers op .85 en .86 bereikbaar, en is er een derde (MEC)?
Klopt het VLAN en is er een vrij adres voor de nieuwe NUC?
Werken de wachtwoorden nog?
Leg wat je aantreft vast, zodat we na deze klus wel een kloppende documentatie hebben.
