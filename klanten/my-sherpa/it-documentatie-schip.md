# MY Sherpa: IT-documentatie van het schip

> Afgesplitst van [my-sherpa.md](my-sherpa.md) op 16 december 2026; daar staat welk §-nummer in welk bestand
> staat. De tekst hieronder is ongewijzigd.

## 2a. IT-documentatie van het schip (B26): startpunt, niet waarheid

*Bron:* B26, twee ticketopmerkingen aan Losseny (schrijver en datum [onbekend]; aangeleverd door Losseny op 3 december 2026).
Die vatten de "IT-Documentation V5.0" van MY 815 (= M/Y Sherpa) samen; **gezegd** in B26: Dennie heeft dat document gedeeld.
Het document zelf is niet aangeleverd.

**Betrouwbaarheid.** **Gezegd** (B26, tweede opmerking): Mathew van Yacht Living Solutions kan niet bevestigen dat de
documentatie nog klopt; zij hebben de afgelopen jaren weinig aan het schip gedaan. Alles in de tabel hieronder is daarom
`[onbekend]` tot het aan boord of op afstand is nagegaan. Niets hiervan is door Claude te controleren: het gaat om het netwerk
van het schip, niet om code.

**Wachtwoorden:** staan in het documentatiebestand bij Dennie, bewust niet in het ticket (B26). Opvragen bij Dennie en in
Bitwarden bewaren; **niet** in deze repo (CLAUDE.md §6).

| Onderdeel | Volgens de documentatie (B26) | Aangetroffen (datum, wie) |
|---|---|---|
| VLAN voor CCTV en security | VLAN 33, `10.1.33.0/24`, gateway `10.1.33.254` | [onbekend] |
| Bestaande Paxton-server | NUC "MY815-Paxton001", `10.1.33.80`, switchpoort 1/0/42 op MY815_CCTV_ASW001 ("LAN NUC Paxton"), met een Net2-login | [onbekend]; Net2-versie [onbekend] |
| Net2-controller LD Crew Entrance | `10.1.33.85`, poort 1/0/45 | [onbekend] |
| Net2-controller MD Crew Entrance | `10.1.33.86`, poort 1/0/47 | [onbekend] |
| Net2-controller MEC | in de lijst, maar zonder IP-adres | [onbekend]; bestaat hij? |
| Deurintercom | Axis P8221, `10.1.33.95`; de deurtelefoon op DHCP | [onbekend] |
| Switches | Cisco 2960-X: MY815_CCTV_ASW001 (48 poorten), ASW002 (24 poorten) | [onbekend] |
| CCTV-NUC's | `10.1.33.70` tot `.72` | [onbekend] |
| Milestone-server | `10.1.33.15` | [onbekend] |
| Vrij adres voor de nieuwe NUC | in VLAN 33; `.80` is bezet | [onbekend]; nog te kiezen |

**Wat dit nieuw maakt** (*Gevonden*, Claude, 3 december 2026, uit B26):

1. **Er staat al een Paxton-NUC met Net2** (volgens de documentatie). B24 sprak van "de NUC die ze hebben gekocht"; dat
   kan een **vervanger** zijn of een **tweede** machine. Dat verandert de klus: bij vervanging moet de bestaande
   Net2-database mee (back-up vóór de start, en *waarschijnlijk* een migratie naar de nieuwe installatie). Deze vraag stelt
   B26 zelf ("Vraag de boot dus eerst").
2. **Er zijn controllers aan boord** (twee met een IP-adres, mogelijk een derde, MEC). Daarmee is P-4 grotendeels
   beantwoord: het gaat *waarschijnlijk* niet alleen om software, want de controllers moeten in Net2 zichtbaar zijn.
3. **Er draait Milestone in hetzelfde VLAN** (`10.1.33.15`). Dat maakt P-5 (koppeling met Milestone, zoals bij RoMEA)
   relevanter; of die koppeling er nu is of gewenst is: [onbekend].
4. **Springplank voor remote** (**voorstel** in B26): een sessie op een CCTV-NUC of de Milestone-server, die in hetzelfde
   VLAN zitten. Dat is een mogelijk antwoord op P-1; hoe DZT op die machines komt, is nog [onbekend].

**Controlelijst vóór het installeren** (*bron:* B26, gevraagd aan Losseny; kolom "Aangetroffen" hierboven invullen):

| # | Controle | Uitkomst |
|---|---|---|
| C-1 | Bestaat de Paxton-NUC op `10.1.33.80` nog, en draait daar Net2? Welke versie? | open |
| C-2 | Zijn de controllers op `.85` en `.86` bereikbaar? Is er een derde (MEC), en zo ja op welk adres? | open |
| C-3 | Klopt VLAN 33 (`10.1.33.0/24`, gateway `.254`)? Welk adres is vrij voor de nieuwe NUC? | open |
| C-4 | Werken de wachtwoorden uit de documentatie nog? | open |
| C-5 | Vastleggen wat er is aangetroffen, zodat er na de klus een kloppende documentatie is | open |

*Aanvulling* (voorstel Claude, 3 december 2026, niet besloten), algemene kennis en niet gecontroleerd voor dit schip:
kies een vrij adres pas na een controle op het netwerk (bijvoorbeeld een ping of de ARP-tabel van de switch) én navraag,
omdat apparaten op DHCP (zoals de deurtelefoon) niet in de lijst staan; en leg de uitkomst van C-5 vast in een
klantdossier in dzt-docs en als bijgewerkte versie van de IT-documentatie, met de vraag aan Dennie wie die bijhoudt.
