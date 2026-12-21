# Tweede lezer: steekproef per domein

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026). Overzicht van de controle: [../controle.md](../controle.md).

**Waarom dit bestand bestaat:** de mechanische controle zegt alleen dat een vindplaats bestaat, niet dat de bewering erbij klopt. Losseny
vroeg op 21 december 2026 om de punten die nog openstonden af te maken. Bij de vraag hoeveel beweringen per domein nagelopen moesten worden,
liet Losseny de keuze aan Claude (*"doe wat je denkt dat het beste is"*). Claude koos 13 per domein, dezelfde maat als de steekproef bij de proef met Uren.

**Hoe gedaan:**

1. `scripts/steekproef.py` trekt per domein 13 beweringen met een vaste startwaarde (20261221). Een bewering is een zin met een eigen
   vindplaats uit de regels Wat, Stand in v1, Wie, Schermen, Routes, Regels en Gegevens. Niet getrokken: de regel Toets (de toetsen zijn
   alleen op de koppen gelezen), de ingangen voor het vervolgonderzoek (fase 2 vervallen) en de beschrijvingen die op 21 december 2026
   nog door de verplaatsingen veranderden.
2. Zes lezers (AI-agents, model Opus), elk twee domeinen en twee tegelijk, openden elke vindplaats in de kopie op het meetpunt en gaven een
   oordeel: `klopt`, `klopt deels` (de kern klopt, een detail niet) of `klopt niet`.
3. Claude telde de uitkomsten na uit de ingevulde bestanden.

Opnieuw doen: draai `python3 -I development/dzt-portal-v2/v1/scripts/steekproef.py` vanuit de hoofdmap van dzt-personal. Bestaande
bestanden worden niet overschreven; haal ze eerst weg voor een nieuwe trekking.

## Uitkomst

| Domein | Beweringen in het domein | Klopt | Klopt deels | Klopt niet | Bestand |
|---|---|---|---|---|---|
| Command, Kantoor en assistent | 2005 | 10 | 3 | 0 | [command-kantoor-en-assistent.md](command-kantoor-en-assistent.md) |
| Geld | 445 | 13 | 0 | 0 | [geld.md](geld.md) |
| Klanten | 1507 | 13 | 0 | 0 | [klanten.md](klanten.md) |
| Mail en communicatie | 1393 | 11 | 2 | 0 | [mail-en-communicatie.md](mail-en-communicatie.md) |
| Marketing | 292 | 12 | 1 | 0 | [marketing.md](marketing.md) |
| Platform | 1390 | 12 | 1 | 0 | [platform.md](platform.md) |
| Privé | 138 | 12 | 1 | 0 | [prive.md](prive.md) |
| Sales | 756 | 13 | 0 | 0 | [sales.md](sales.md) |
| Schil en Home | 1565 | 10 | 3 | 0 | [schil-en-home.md](schil-en-home.md) |
| Team en leren | 398 | 12 | 1 | 0 | [team-en-leren.md](team-en-leren.md) |
| Uren en reizen | 1897 | 12 | 1 | 0 | [uren-en-reizen.md](uren-en-reizen.md) |
| Werk | 2040 | 11 | 2 | 0 | [werk.md](werk.md) |
| **Totaal** | **13.826** | **141** | **15** | **0** | |

Van de 156 beweringen klopten er 141 (90 procent) helemaal en 15 deels. Geen enkele bewering klopte niet. Elke vindplaats wees naar
de goede code.

## Wat de afwijkingen gemeen hebben

De 15 keer `klopt deels` zijn van drie soorten:

- **Een voorwaarde valt weg** (bijvoorbeeld KTM-02, MKT-30, SVC-23): de bewering noemt de hoofdregel en laat een uitzondering of extra
  eis weg.
- **De vindplaats dekt niet alles wat de bewering zegt** (bijvoorbeeld CHT-16, HOM-59, IDT-27, PRV-22, PRF-13, HRO-09, URN-42): een
  waarde staat in een migratie of de CSS, een scherm staat in een ander bestand dan de servercontrole, of een regelbereik is te ruim of
  te krap.
- **De bewering zegt iets net anders dan de code** (bijvoorbeeld KTH-17 "van" waar de code "aan" zegt, MLK-01 "altijd" waar het voor één
  soort fout geldt, SVC-21 "alleen" waar er een vaste zin bij komt).

## Wat dit zegt en wat niet

- De steekproef zegt iets over beweringen met een vindplaats in de genoemde regels. Over de toetsen, de onderwerpbestanden (knelpunten,
  herkomst en dergelijke) en wat de schrijvers hebben weggelaten, zegt ze niets.
- Met 13 beweringen per domein is een uitkomst per domein grof: één afwijking meer of minder verandert het beeld van een domein.
- Bij de verplaatsingen van 21 december 2026 lazen schrijvers zeven bestanden helemaal opnieuw. Daar vonden ze meer afwijkingen,
  waaronder een die de werking raakt: de knop Vraag Chief doet niets (zie [../indeling-nagelopen/doorgevoerd.md](../indeling-nagelopen/doorgevoerd.md)).
  Waar een bestand helemaal opnieuw gelezen wordt, komt dus meer boven dan in deze steekproef.
- De 15 afwijkingen zijn op 21 december 2026 hersteld in de beschrijvingen (Losseny: *"verbeter de 15 afwijkingen"*). Claude keek elke vindplaats van de lezer eerst zelf na in de kopie op het meetpunt; de tabellen per domein tonen de bewering zoals die bij het lezen was.

## Logboek

- **21 december 2026** (Losseny: *"doe wat je denkt dat het beste is"*; Claude deed het): steekproef getrokken, gelezen door zes lezers met Opus en nageteld.
- **21 december 2026** (Losseny: *"verbeter de 15 afwijkingen"*; Claude deed het): de 15 beweringen met `klopt deels` verbeterd in hun functionaliteit, na eigen controle in de code. Daarbij bleek de lengtetoets van KTM-29 op `kantoor/routes.mjs:605` te staan, niet op 604.
