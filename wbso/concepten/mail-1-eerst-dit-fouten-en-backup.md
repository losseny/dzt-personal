# Mail 1 van 3 (concept): dingen die ik tegenkwam die mogelijk fout gaan

- **Wat het is:** een concept voor een korte mail aan Dennie over zeven dingen in Neryx die mogelijk fout gaan of kunnen
  gaan, en die nog verder onderzocht moeten worden. ~~**Niet verstuurd.**~~ **Verstuurd op 6 december 2026** aan Dennie, vanuit het
  Gmail-concept, door Claude op verzoek van Losseny (*"oke dan kan je versturen"*). Geschreven door Claude in de naam van Losseny, op
  5 december 2026. Dit is de eerste van drie mails; de volgorde is: deze eerst, dan mail 2 (de beslissingen voor de WBSO),
  dan mail 3 (de antwoorden op zijn elf vragen).
- **Toon aangepast op 5 december 2026** (op verzoek van Losseny: *"mail 1 moet meer zijn van dingen die ik heb gevonden die
  potentieel fout gaan of kunnen gaan? Moet nog verder onderzocht worden"*). De eerste versie noemde het "fouten" en stelde
  ze als vaststaand; dat is nu: gezien in de code, niet getest, nog te onderzoeken.
- **Waar het op steunt:** `~/Projects/roadmap/internal/neryx-v1-technische-problemen.md` (CC-30 tot en met CC-35) en
  `internal/neryx-functiekaart.md` §6. Claude heeft elk punt in de code nagelezen (neryx `c4df0cb`). **Niets is getest op
  een echt systeem, en wat in productie is ingesteld, is niet gezien.**
- **Ingevuld op 5 december 2026** (Losseny: *"nog niet op de server gekeken"*): dat staat nu in de mail.
- **Ingevuld op 6 december 2026** (voorstel van Claude, overgenomen door Losseny: *"ja neem alle drie over"*): wat Losseny
  als eerste uitzoekt. **Let op: "deze week" is de week van 7 december 2026; pas het aan als je de mail later verstuurt.**
  Er staan geen invulplekken meer in deze mail.
- **Vóór het versturen zelf doen:** nagaan of je achter elke zin staat.
- **Aangepast op 6 december 2026** (Losseny: *"dennie is vanaf vandaag op zakenreis dus als we iets met hem doornemen of hij
  zelf dingen moet doornemen of bevesten zal het waarschijlijk zijn wanneer hij tijd heeft of wanneer hij terug is"*;
  Claude schreef de zinnen, voorstel, door Losseny na te lezen): "deze week" is nu "in de week van 7 december"; erbij dat een kort antwoord op de twee vragen over de back-up
  genoeg is en de rest kan wachten.

---

**Aan:** Dennie
**Onderwerp:** Neryx: zeven dingen die mogelijk fout gaan, om verder uit te zoeken

Hoi Dennie,

Bij het nalopen van Neryx voor de WBSO kwam ik een paar dingen tegen die niets met de subsidie te maken hebben, maar die
mogelijk fout gaan of fout kunnen gaan. Ik heb ze in de code gelezen, niet getest, en ik weet niet hoe het in productie is
ingesteld. Het zijn dus geen vastgestelde problemen: het zijn punten die ik verder wil uitzoeken, en ik wil dat jij ze
kent.

| # | Wat ik in de code zag | Wat er daardoor mis kan gaan | Wat nog uitgezocht moet worden |
|---|---|---|---|
| 1 | De back-up van de database is gebouwd, maar de README zegt dat het toegangsbewijs voor de opslag nog aangemaakt moet worden (volgens de README door jou), en dat er geen waarschuwing komt als de back-up mislukt. De sleutel om terug te lezen staat volgens de README alleen bij Amine | Mogelijk loopt de back-up niet, of kunnen we hem niet teruglezen | Op de server kijken of hij loopt; nagaan waar de sleutel is; één keer teruglezen proberen |
| 2 | Bij het klaarzetten van een herstart van een service en bij "Fix Now" zie ik alleen de controle "ingelogd en toegang tot de site", geen controle op rol of toestemming | Mogelijk kan een klant op zijn eigen recorder een herstart klaarzetten | Proberen met een klantaccount op de testopstelling |
| 3 | De functie die bij elke aanroep de gebruiker ophaalt, kijkt niet of die gebruiker is uitgeschakeld; een andere functie in hetzelfde bestand doet dat wel | Mogelijk houdt iemand die is uitgeschakeld nog toegang tot zijn toegangsbewijs verloopt (hooguit een uur) | Proberen: een gebruiker uitschakelen en kijken of hij er nog in kan |
| 4 | Op de agent staat de shell op afstand standaard aan, als SYSTEM, en worden ongetekende scriptbundels aanvaard. Het installatiescript controleert alleen de sha256, niet de handtekening. Op de server staat de functie standaard uit | De veiligheid hangt dan aan één schakelaar op de server | Nagaan hoe het op onze sites is ingesteld; beslissen of dit de bedoeling is |
| 5 | De tien achtergrondtaken van de server worden gestart zonder toezicht; de functie die daarop moet letten, is geschreven maar wordt niet gebruikt | Mogelijk stopt een taak (bijvoorbeeld het opschalen van tickets) zonder dat iemand het merkt | In de logs van productie kijken of dit al eens is gebeurd |
| 6 | "Failover voor opname ingericht" krijgt in de agent en op de server de waarde van die voor de Management Server | Het scherm voor failover kan iets anders zeggen dan er is | Nakijken bij een site met failover |
| 7 | In het oude meldingspad telt een ontbrekende meting als 0, en een ontbrekend cameraveld als "in orde" | Mogelijk levert een agent die niet kan meten "gezond" op | Nagaan of dit pad nog meldingen stuurt, en een geval naspelen |

Het eerste punt vind ik het belangrijkst, omdat het over alle gegevens gaat. Twee vragen daarbij:

- Is dat toegangsbewijs er inmiddels?
- Weet jij waar de sleutel staat om terug te lezen?

Ik weet dat je op reis bent. Een kort antwoord op deze twee vragen is genoeg; de rest kan wachten tot je tijd hebt of
terug bent.

Ik heb zelf nog niet op de server gekeken of de back-up loopt; dat doe ik als eerste.

Ik begin in de week van 7 december met de back-up en met de punten 2 en 3; die kan ik op de testopstelling naspelen.

De plekken in de code staan in de dzt-roadmap (`internal/neryx-v1-technische-problemen.md`, CC-30 tot en met CC-35). Als
jij van een van deze punten al weet hoe het zit, hoor ik het graag; dat scheelt uitzoeken.

Over de WBSO stuur ik je een aparte mail.

Groet,
Losseny
