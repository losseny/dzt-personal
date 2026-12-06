# HVC — HVC-tender: concept kwaliteitshandboek en informatiebeveiligingsbeleid (30 november 2026)

- **Wat het is:** een mailwisseling van vijf berichten over de twee verificatiestukken voor de HVC-tender (knock-out 3.20): Dennie vraagt om review, Edwin reviewt, Dennie verwerkt, Edwin maakt vier extra stukken en vraagt Jona en Losseny om die te controleren.
- **Van / aan / cc:**
  1. Dennie Zaad aan Edwin Nieuwenhuyse, Jona van der Kroon en Losseny; geen cc.
  2. Edwin Nieuwenhuyse aan Dennie Zaad; cc Jona en Losseny.
  3. Dennie Zaad aan Edwin Nieuwenhuyse; cc Jona en Losseny.
  4. Edwin Nieuwenhuyse aan Dennie Zaad; cc Jona en Losseny.
  5. Edwin Nieuwenhuyse aan Dennie Zaad, Jona en Losseny; geen cc.
- **Datum en tijd (Nederlandse tijd; Gmail geeft UTC, in deze periode UTC+1):**
  1. maandag 30 november 2026, 15:59
  2. vrijdag 4 december 2026, 14:29
  3. vrijdag 4 december 2026, 16:11
  4. vrijdag 4 december 2026, 17:16
  5. vrijdag 4 december 2026, 17:50
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Re: HVC-tender: concept kwaliteitshandboek en informatiebeveiligingsbeleid", thread-id `1a22cf85ba3f6cc0`.
- **Bijlagen:** geen. De mails verwijzen naar Google Docs in de Drive-map Verificatiestukken (niet geopend).
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026.

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; de woorden zijn niet gewijzigd. Links die Gmail via `google.com/url?q=...` omleidt, zijn teruggebracht tot het doeladres.

### Bericht 1 — Dennie Zaad, 30 november 2026, 15:59

> Hoi Edwin, Jona en Losseny,
>
> Voor de HVC-tender (knock-out 3.20) moeten bij de verificatie na de gunning (6 januari) twee stukken klaarliggen: een kwaliteitshandboek en een informatiebeveiligingsbeleid. Van beide staat een concept (versie 0.1) in de Drive-map Verificatiestukken:
>
> - Kwaliteitshandboek DZT: https://docs.google.com/document/d/1x53v70eqvIFvj8P4AsXCZ9Gf9tLDLYW6N2i3p0meUzE/edit
> - Informatiebeveiligingsbeleid DZT: https://docs.google.com/document/d/1gY2_Hby4VGm2GHegwYvBBy2y4Tjcvq8A5W-5yVfgPNE/edit
>
> Het handboek volgt de opbouw van ISO 9001, het beleid de onderwerpen van ISO 27001. We zijn niet gecertificeerd; de stukken laten zien dat we op een gelijkwaardige manier werken.
>
> Willen jullie ze lezen en in het document opmerkingen zetten waar iets niet klopt met hoe we echt werken? Let vooral op:
> - Edwin: de rollen, het projectproces en de rapportage aan de klant.
> - Jona: support, onderhoud, piket en het werk op locatie (VCA).
> - Losseny: de beveiligingsmaatregelen, het patchproces, monitoring met NERYX en het eigen softwareproces. In het beleid sta jij als uitvoerder van techniek en security.
>
> Graag jullie opmerkingen vóór 11 december. Daarna stel ik beide stukken in december vast.
>
> With kind regards,
>
> [handtekening weggelaten]

### Bericht 2 — Edwin Nieuwenhuyse, 4 december 2026, 14:29

> Hoi Dennie,
>
> Ik heb beide concepten gelezen. Ze zijn goed en herkenbaar; mijn opmerkingen staan in de documenten als suggesties (track changes, groene tekst, per stuk te accepteren of af te wijzen) en als opmerkingen waar een keuze of controle bij jou ligt. Hieronder een overzicht.
>
> *Kwaliteitshandboek – suggesties*
>
> - §4 Toepassingsgebied: zin dat ingehuurde krachten (zzp'ers, medewerkers van partnerbedrijven) onder dezelfde afspraken, processen en eisen werken als medewerkers in loondienst. Relevant omdat ik als externe in de rollentabel sta.
> - Rollentabel: "bij afwezigheid neemt [naam vervanger] deze rol waar" bij de projectmanager. Naam graag invullen.
> - §6 Doelstellingen: "100% binnen de afgesproken tijd" wordt "minimaal 95%; elke overschrijding wordt geanalyseerd". 100% levert bij de eerste overschrijding een aantoonbare afwijking op.
> - §7 Communicatie: buiten kantoortijd handelt de piketengineer een P1 af en informeert de klant direct; de projectmanager neemt de communicatie de volgende werkdag over. Plus: via WhatsApp geen toegangsgegevens, beelden of persoonsgegevens.
> - §8 Projecten: wie elke poort aftekent (projectmanager, en bij functioneel ontwerp en oplevering ook de klant) en een vast rapportageritme naar de klant (standaard tweewekelijks).
> - §9 Evaluatie: klanttevredenheid meten (ISO 9001 §9.1.2 vraagt dit), wie de interne audit doet, en eerste audit en directiebeoordeling in Q1 2027.
>
> *Kwaliteitshandboek – opmerkingen*
>
> - Beschikbaarheid 98%: toetsen tegen de SLA-eis in het HVC-bestek.
> - De verwezen stukken (Procesboek, testplan, opleverdocument, maandrapport) moeten op 6 januari bestaan; voorstel om een lijst met links in de map Verificatiestukken te zetten.
> - Milestone Premier Partner-status, MCIT/MCIE/MCDE- en VCA-certificaten controleren en kopieën klaarleggen.
> - Opmaak kwaliteitsbeleid (de vier punten als lijst) en een wijzigingshistorie toevoegen (ISO 9001 §7.5).
>
> *Informatiebeveiligingsbeleid – suggesties*
>
> - §1: ingehuurde krachten die op een eigen apparaat werken, voldoen aan dezelfde eisen als in 4.4 en gebruiken MFA.
> - Rollentabel: vervanger bij Losseny, en Losseny "bereidt de security-check voor" in plaats van die zelf uit te voeren; in §6 de zin dat iemand anders de check uitvoert.
> - Uitgangspunt "Geen beelden bij DZT": uitzondering voor storingsonderzoek met toestemming van de klant, en opslagmedia uit RMA-apparatuur wissen of teruggeven.
> - 4.2: "gescande route" wordt "goedgekeurde route".
> - 4.9 CRA: de eindrapportage ontbrak (14 dagen na een correctieve maatregel bij een actief misbruikte kwetsbaarheid, binnen een maand bij een ernstig incident) en meldingen lopen via het Single Reporting Platform van ENISA. De meldplicht geldt sinds 11 september 2026.
> - §5 NIS2: concreet gemaakt welke informatie we klanten leveren. De Cyberbeveiligingswet geldt sinds 15 augustus 2026 en HVC zal daar ketenbeveiliging op toetsen.
>
> *Informatiebeveiligingsbeleid – opmerkingen*
>
> - Alle security-taken liggen bij één persoon die net begonnen is: vervanger aanwijzen (voorstel Jona of Mahir).
> - De verwezen procedures (patch- en kwetsbaarheden, DR-plan, in-/uitdienstchecklist, incident en datalek, SBOM, patchlog) moeten op 6 januari bestaan. *Losseny*, kun jij die vóór 18 december als concept aanleveren?
> - Incidentmelding binnen 24 uur: checken of het HVC-contract of de verwerkersovereenkomst korter eist.
> - NERYX Privacy Guard: *Losseny*, verwerkt dit beelden? Zo ja, dan moet dat sporen met "Geen beelden bij DZT".
>
> Groet,
> Edwin
>
> [geciteerd eerder bericht weggelaten]
>
> [handtekening weggelaten]

### Bericht 3 — Dennie Zaad, 4 december 2026, 16:11

> Hoi Edwin,
>
> Dank voor de review, goed werk. Alles staat inmiddels in de documenten. Mijn reactie per onderdeel.
>
> Neem ik over zoals jij voorstelde:
> - Ingehuurde krachten onder dezelfde afspraken (§4 en §1) en MFA op een eigen apparaat.
> - 95% in plaats van 100%, met analyse van elke overschrijding.
> - Piket buiten kantoortijd, en geen toegangsgegevens, beelden of persoonsgegevens via WhatsApp.
> - Poortaftekening, klanttevredenheid, en de eerste audit en directiebeoordeling in Q1 2027.
> - "Goedgekeurde route" in 4.2 en de concrete NIS2-lijst.
> - CRA: de eindrapportage en het Single Reporting Platform van ENISA. De termijnen heb ik nagelopen, die kloppen.
> - Wijzigingshistorie staat in beide stukken en het kwaliteitsbeleid staat als lijst van vier punten.
> - Beschikbaarheid: minimaal 98% per kalendermaand, of hoger als het contract dat vraagt. Dat is gelijk aan het HVC-contract.
> - Interne audit door jou, met de afspraak dat je geen werk toetst waaraan je zelf hebt meegewerkt. De security-check doet een externe partij, zodat niemand eigen werk toetst.
> - De uitzondering op "Geen beelden bij DZT": alleen met schriftelijke toestemming van de klant, en verwijderen na afloop. Opslagmedia uit RMA-apparatuur wissen of teruggeven.
> - Meldtermijn incidenten: ik heb de verwerkersovereenkomst nagelezen. Die vraagt melden "per ommegaande, uiterlijk binnen 24 uur". In 4.10 staat nu: melden aan de klant per ommegaande en uiterlijk binnen 24 uur, of eerder als het contract dat vraagt, rapport binnen 72 uur.
>
> Neem ik anders over dan jij voorstelde:
> - Rapportageritme naar de klant: standaard één keer per maand in plaats van tweewekelijks, of zoals afgesproken in de opdracht. Dat past bij het maandrapport dat het HVC-contract al vraagt. ISO 9001 schrijft geen vaste frequentie voor.
> - NERYX Privacy Guard heb ik uit alle stukken gehaald (handboek, beleid, incidentprocedure en SBOM). Het hoort niet bij deze inschrijving, dus de vraag of het beelden verwerkt hoeft niet meer beantwoord te worden.
>
> Keuzes die ik heb gemaakt:
> - Vervanger van de projectmanager: bij jouw afwezigheid neem ik de rol tijdelijk waar.
> - Vervanger van Losseny: Mahir.
>
> Procedures voor 6 januari: ik heb de ontbrekende stukken zelf als concept opgesteld, zodat Losseny niet vóór 18 december hoeft aan te leveren. De in-/uitdienstchecklist, het SBOM-stuk en het patchlog-sjabloon staan in de map Verificatiestukken (07, 08 en 09), naast de concepten voor incident, patch, exit en DR. Losseny, jij reviewt ze zodra we de opdracht hebben.
>
> Verificatiestukken: de lijst met links per stuk staat in de map: 00 Overzicht verificatiestukken <https://docs.google.com/document/d/1KUOH8M4p6eXlKDCKJrM_A3RtfMSFFh_bkaV8jPUG8wM/edit>. Nog open zijn het Procesboek, het testplan met aftekenformulier, en een ingevuld opleverdocument en maandrapport als voorbeeld. Die vind ik niet in Drive. Kun jij zeggen waar die staan of wie ze maakt?
>
> Certificaten: in Drive vind ik alleen mijn MCIE uit 2024 en één VCA-certificaat uit 2023. Ik haal de actuele Milestone-certificaten en het Premier Partner-bewijs uit het Milestone-portaal. Jona, kun jij je VCA-bewijs aanleveren?
>
> Groet,
> Dennie
>
> With kind regards,
>
> [handtekening weggelaten]
>
> [geciteerd eerder bericht weggelaten]

### Bericht 4 — Edwin Nieuwenhuyse, 4 december 2026, 17:16

> Hoi Dennie,
>
> Dank voor het verwerken. Het Procesboek, het testplan met aftekenformulier en een ingevuld opleverdocument en maandrapport als voorbeeld bestaan nog niet. Ik maak ze.
>
> Groet,
> Edwin
>
> [geciteerd eerder bericht weggelaten]
>
> [handtekening weggelaten]

### Bericht 5 — Edwin Nieuwenhuyse, 4 december 2026, 17:50

> Hoi Dennie, Jona, Losseny,
>
> De vier open stukken staan als concept in de map Verificatiestukken, genummerd na Dennie's 09:
>
> - 10 DZT Procesboek <https://docs.google.com/document/d/1WZ8nwnX5YoaKxfe-4w5gX2LE6C9ed6lOBtC_DWj5pvI/edit>: de vijf kernprocessen uit handboek §8 (offertes, projecten, inkoop en levering, garantie en RMA, support en onderhoud), elk met trigger, stappen, eigenaar, controlepunten en wat we bewust niet doen. Het volgt jouw versie van het handboek: maandelijkse rapportage, jij als vervanger van de projectmanager, geen Privacy Guard.
> - 11 Testplan met aftekenformulier <https://docs.google.com/document/d/1DXF2ZHzt9ND1Bha3SHwZyRKjzR5QaRlf_x_Z6i212OQ/edit>: controles voor server, client-pc en camera's, met OK/NOK per regel en aftekening door een tweede engineer (wie inricht, tekent niet zelf af).
> - 12 Opleverdocument, voorbeeld <https://docs.google.com/document/d/14SxRRMj63ABzeRp5vpmly_uaAenbGWBc7-344oHhSCs/edit>: ingevuld met poortaftekeningen, testresultaten, restpunten met eigenaar en datum, overgedragen documentatie en aftekening.
> - 13 Maandrapport, voorbeeld <https://docs.google.com/document/d/1OVwc9WRSAY7IyZx2Hwt2D6u8JrkD9D8xQF_e53Z4nCk/edit>: beschikbaarheid tegen de 98%-norm, tickets per prioriteit met reactie- en oplostijden, een overschrijding met analyse, updates en adviezen.
>
> In 00 Overzicht verificatiestukken <https://docs.google.com/document/d/1KUOH8M4p6eXlKDCKJrM_A3RtfMSFFh_bkaV8jPUG8wM/edit> heb ik ze toegevoegd onder "In deze map", met link en status "concept, check Jona en Losseny vóór 11 december". Uit "Nog open" heb ik ze weggehaald. Zet jij de status op "klaar" zodra ze gecheckt zijn?
>
> Twee kanttekeningen:
>
> - De voorbeelden (12 en 13) gebruiken fictieve gegevens en zijn bovenaan zo gemarkeerd. Als we een echt opleverdocument of maandrapport hebben dat we kunnen anonimiseren, is dat bij de verificatie sterker.
> - In het procesboek heb ik drie werkafspraken zelf ingevuld: een tweede persoon controleert elke offerte, offertes volgen we op na 10 werkdagen, en een ticket sluit na 3 werkdagen zonder reactie van de klant. Klopt dat met hoe we werken?
>
> *Jona en Losseny*, willen jullie vóór 11 december checken of dit klopt met de praktijk? Zet je opmerkingen direct in de documenten.
>
> - *Jona*: procesboek proces 5 (support, onderhoud, piket) en proces 2 (installatie op locatie), en het testplan: ontbreken er controles die jullie nu wel doen?
> - *Losseny*: het testplan op de beveiligingsregels (A10–A13, B8–B9, C3), procesboek proces 4 (wissen van opslagmedia bij RMA) en het onderdeel updates en beveiliging in het voorbeeld-maandrapport.
>
> Groeten en goed weekend!
>
> Edwin
>
> [geciteerd eerder bericht weggelaten]
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

**Rol van Losseny per bericht:** bericht 1 en 5: geadresseerde (Aan). Bericht 2, 3 en 4: alleen in de cc, maar in bericht 2 en 3 wordt hij in de tekst bij naam aangesproken.

Wat er van Losseny gevraagd wordt, in de stand na bericht 5:

1. **Review van het kwaliteitshandboek en het informatiebeveiligingsbeleid** (Dennie, bericht 1), met aandacht voor "de beveiligingsmaatregelen, het patchproces, monitoring met NERYX en het eigen softwareproces". Opmerkingen in de documenten zelf. Deadline: "Graag jullie opmerkingen vóór 11 december."
2. **Check van de vier nieuwe stukken van Edwin** (bericht 5): "het testplan op de beveiligingsregels (A10–A13, B8–B9, C3), procesboek proces 4 (wissen van opslagmedia bij RMA) en het onderdeel updates en beveiliging in het voorbeeld-maandrapport". Opmerkingen direct in de documenten. Deadline: "willen jullie vóór 11 december checken of dit klopt met de praktijk?"
3. **Review van de procedures 07, 08 en 09 en de concepten voor incident, patch, exit en DR** (Dennie, bericht 3): "Losseny, jij reviewt ze zodra we de opdracht hebben." Geen datum; de voorwaarde is dat DZT de opdracht krijgt.

Vervallen of beantwoord door een ander:

- Edwins vraag in bericht 2 ("*Losseny*, kun jij die vóór 18 december als concept aanleveren?") is vervallen: Dennie heeft de stukken zelf opgesteld, "zodat Losseny niet vóór 18 december hoeft aan te leveren" (bericht 3).
- Edwins vraag in bericht 2 of NERYX Privacy Guard beelden verwerkt, is vervallen: Dennie heeft Privacy Guard uit alle stukken gehaald; "de vraag of het beelden verwerkt hoeft niet meer beantwoord te worden" (bericht 3).

Besluiten die Losseny raken (Dennie, bericht 3): vervanger van Losseny voor de security-rol is Mahir; de security-check wordt door een externe partij gedaan.

Taken van anderen: Jona levert zijn VCA-bewijs aan en checkt procesboek proces 5 en 2 en het testplan (vóór 11 december); Dennie haalt de Milestone-certificaten op, stelt de stukken in december vast en zet de status op "klaar"; Edwin maakte de stukken 10 tot en met 13.

**Genoemde data:** verificatie na gunning 6 januari (jaar niet genoemd; uit de context 2027); review vóór 11 december 2026.
**Ticket- of projectnummers:** staan niet in de mails. Wel: knock-out 3.20 van de HVC-tender.
