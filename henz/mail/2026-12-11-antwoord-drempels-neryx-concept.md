# Mail (concept): Re: Fwd: [ORANGE] henz, RAM at 76.6% (antwoord over de drempels)

- **Van:** Losseny · **Aan:** Dennie Zaad · **Cc:** Jona van der Kroon
- **Stand op 10 december 2026:** **concept, nog niet verstuurd.** Verzending gepland op vrijdag 11 december 2026 rond
  07:59 (Nederlandse tijd).
- **Stand op 11 december 2026:** **verstuurd** op 11 december 2026, 08:06 (bericht `1a263ed4865ff728`, aan Dennie, cc Jona); reactie van Dennie: [2026-12-11-drempels-neryx-reactie-dennie.md](2026-12-11-drempels-neryx-reactie-dennie.md).
- **Gmail:** antwoord in de draad "Fwd: [ORANGE] henz — RAM at 76.6%", thread `1a25cd3ba5647ca0`; concept-id
  `r5677787815201397707`.
- **Geschreven door:** Claude, 10 december 2026, op verzoek van Losseny (*"schrijf een antwoord aan dennie over de
  drempels"*). Als concept gezet en ingepland op zijn verzoek (*"ja zet het als concept in gmail dat 8 uur morgen
  automatisch verstuurd mag worden"*).
- **Hoe het verstuurd wordt:** Gmail kan via de koppeling niet zelf gepland versturen. Er staat een eenmalige taak in de
  sessie van Claude (taak `8934e2be`) die het concept verstuurt. **Die taak bestaat alleen zolang die sessie open is.**
  Is de sessie dicht, dan blijft het concept staan en verstuurt Losseny het zelf. Is het concept weg of al verstuurd,
  dan verstuurt de taak niets. Wat Losseny vóór die tijd in het concept wijzigt, gaat mee.
- **Waarom het hier staat:** antwoord op de vraag van Dennie van 9 december 2026
  ([mail](2026-12-09-ram-drempel-neryx-dennie.md)); de onderbouwing staat in [../henz.md](../henz.md) §5.
- **Let op:** de mail zegt toe dat Losseny in productie kijkt en Henz daarna op 90/95 zet. Dat is een toezegging zodra
  de mail weg is.

---

Hoi Dennie,

Ik heb het uitgezocht in de code van Neryx. Kort: de drempels zijn per site aan te passen, en dat is voor Henz in
november al gebouwd. Het lijkt alleen niet actief te zijn in productie.

**Hoe het werkt**

De standaard geldt voor elke site zonder eigen instelling:

| Meting | Oranje | Rood |
|---|---|---|
| CPU | vanaf 70% | vanaf 90% |
| RAM | vanaf 75% | vanaf 90% |
| Vrije schijfruimte | onder 20% | onder 10% |

Per site kun je daarvan afwijken met een eigen waarde voor CPU, RAM of schijf. Dat gaat nu alleen via de API (als admin
of technician); er is nog geen scherm voor in het dashboard.

**Wat er bij Henz aan de hand is**

Amine heeft dit op 23 november gebouwd op jouw verzoek van 19 november, met Henz op 90% oranje en 95% rood. De
documentatie zegt ook dat Henz zo staat. Maar de melding van woensdag kwam bij 76,6%, en dat past precies bij de
standaard van 75%. Voor Henz staat er in productie dus waarschijnlijk geen eigen waarde.

De wijziging voegt alleen het veld toe; de waarde voor Henz moet daarna apart gezet worden. Ik zie drie mogelijke
oorzaken: dat is nooit gebeurd, de waarde is later verloren gegaan, of de versie met deze wijziging draait niet in
productie. Welke het is, weet ik nog niet: ik heb alleen de code gelezen en nog niet in productie gekeken.

**Wat ik voorstel**

1. Ik kijk in productie of de waarde bij Henz gevuld is en of de wijziging er draait.
2. Staat hij er niet, dan zet ik Henz op 90/95, zoals je in november vroeg.
3. Daarna laat ik je weten wat de oorzaak was.

**Twee dingen die je moet weten**

- De gezondheidsscore gebruikt eigen, vaste grenzen (RAM 70 en 90) en kijkt niet naar de instelling per site. Henz
  blijft dus punten verliezen op RAM, ook met 90/95. Als je dat anders wilt, is dat een aparte aanpassing.
- De melding raadt aan de Milestone-services te herstarten om geheugen vrij te maken. Voor een server die bewust rond
  83% draait, is dat geen goed advies.

Wil je dat ik Henz op 90/95 zet zodra ik heb gezien wat er in productie staat, of wil je andere waarden?

Groet,
Losseny
