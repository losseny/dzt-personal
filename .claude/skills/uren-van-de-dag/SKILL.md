---
name: uren-van-de-dag
description: Houd het urenlog van Losseny bij en maak er uren van. Gebruik dit bij "log vandaag", "werk mijn log bij", "log: gebeld met Dennie", "wat heb ik vandaag of gisteren gedaan", "maak mijn uren", "schrijf mijn uren voor <dag>", of als hij de uren van een week wil bijwerken. Claude logt met tijden uit de chats, commits, verstuurde mail en het portaal, groepeert wat bij elkaar hoort, en schrijft pas na akkoord in het portaal.
---

# Uren van de dag

Volg altijd `CLAUDE.md` (herkomstregel, geen emoji's, geheimen). Doel: per dag een urenvoorstel waarin elke regel zegt
**hoe lang**, **waarop** (project, taak of ticket) en **waar het uit blijkt**. Er wordt niets in het portaal gezet zonder
akkoord van Losseny, en het **indienen** van de week doet hij zelf in de Uren-app.

## Hoe het werkt

*Besluit Losseny, 17 december 2026:* een log van zijn taken, *"en dat dan groepeer door te kijken naar de tijd en de taken die bij
elkaar horen"*. **Claude logt** (*"jij logt"*). Hoe er gegroepeerd wordt staat nog niet vast: *"ik denk dat we het moeten doen en
dan kan ik feedback geven om het rond te krijgen"*.

Drie stappen: **log** (wat en wanneer), **groeperen** (wat hoort bij elkaar), **uren** (in het portaal, na akkoord).

| Losseny zegt | Wat je doet |
|---|---|
| "log vandaag", "werk mijn log bij" | Stap 1 en 2: het dagbestand maken of aanvullen tot nu |
| "log: gebeld met Dennie, 10:00 tot 10:20" | Eén regel erbij, bron "gezegd door Losseny". Geen tijd genoemd: neem de tijd van zijn bericht als begin, en vraag alleen wat echt ontbreekt |
| "maak mijn uren", "uren voor <dag>" | Alle stappen |

**Bestand:** `planning/JJJJ/<maand>/uren/JJJJ-MM-DD.md`, naar `_sjablonen/urenlog.md`. Eén per dag. Bestaat het al, vul dan aan en
laat staan wat Losseny heeft gezegd of verbeterd.

**Automatisch (sinds 17 december 2026):** Losseny: *"log wel automatisch, want anders missen we sws veel"*. Een Stop-hook in
`~/.claude/settings.json` schrijft na elk antwoord van Claude, in elke map, het ruwe log van die dag naar
`~/.claude/urenlog/JJJJ-MM-DD.md` (alleen op deze Mac, niet in git; de berichten staan er ingekort in). Gaat het mis, dan staat dat in
`~/.claude/urenlog/fouten.txt`.

- **Begin bij dat ruwe log.** Het blijft bestaan als oude chats worden opgeruimd; Claude Code bewaart die standaard 30 dagen.
  Heb je de hele berichten nodig, gebruik dan het script van stap 1.
- **Wat er niet in staat:** werk buiten de chat (bellen, op locatie, vergaderen). Dat blijft een vraag aan Losseny.
- **Gemiste dagen:** kijk bij elke vraag over uren of er werkdagen zijn met een ruw log maar zonder uren in het portaal
  (`mijn_week_lezen`), deze en vorige week. Noem ze in één regel; werk ze pas uit als Losseny dat wil.

## 1. Verzamelen (alles van die ene dag, Nederlandse tijd)

1. **Chats met Claude** (de ruggengraat: hier staan de tijden):
   ```bash
   python3 -I .claude/skills/uren-van-de-dag/scripts/dag-uit-transcripties.py JJJJ-MM-DD
   ```
   Het script leest `~/.claude/projects/*/*.jsonl`, toont de berichten van Losseny met tijd, map en chattitel, en groepeert
   ze in blokken (nieuw blok na 30 minuten stilte; aan te passen met `--pauze`). Alleen lezen.
   - **Voor het log:** dezelfde opdracht met `--log` geeft per stuk werk de begin- en eindtijd, met de gaten ertussen. Een regel
     loopt tot de volgende regel. Eén chat kan over meer taken gaan en één taak over meer chats: kijk dus naar de berichten
     zelf en splits of hernoem de regel.
   - **Privé eruit:** chats die niet over werk gaan (bijvoorbeeld een muis repareren) tellen niet. Twijfel: vragen.
   - De tijd tussen het eerste en laatste bericht van een blok is een **ondergrens**: werk vóór het eerste bericht,
     na het laatste, en werk buiten de chat (bellen, inloggen bij een klant, lezen) zie je niet.
2. **Commits** van die dag in de eigen repo's:
   ```bash
   for r in ~/Projects/dzt-personal ~/Projects/roadmap ~/Projects/*/; do
     [ -d "$r/.git" ] && git -C "$r" log --all --since="JJJJ-MM-DD 00:00" --until="JJJJ-MM-DD 23:59" \
       --format="%ad %h %s" --date=format:%H:%M 2>/dev/null | sed "s|^|$(basename $r): |"
   done
   ```
3. **Verstuurde mail:** Gmail `in:sent after:JJJJ/MM/DD before:<dag+1>` (onderwerp en tijd).
4. **Portaal:** `mijn_werk` en `werk_lezen` voor tickets die die dag zijn bijgewerkt; `mijn_week_lezen` voor de uren die
   **al** geschreven zijn (nooit dubbel schrijven).
5. **Weekplanning:** `planning/JJJJ/<maand>/planning-week-NN.md`, het blok van die dag en de logboekregels.

## 2. Log en groepen

1. **Log:** een regel per stuk werk, op volgorde van tijd. Schrijf op wat Losseny **deed**, niet de titel van de chat. Zet het ticket
   erbij als dat uit een bron blijkt; anders leeg laten.
2. **Chats door elkaar:** een minuut telt maar één keer, ook als er meerdere chats tegelijk liepen. De tijd gaat naar de chat waarin
   hij op dat moment schreef.
3. **Groeperen** (*voorstel* Claude, tot Losseny het vaststelt), in deze volgorde:
   1. zelfde ticket;
   2. geen ticket: zelfde klant of project **en** hetzelfde doel (WBSO-feedback lezen, bespreken en mailen is één taak);
   3. korte handelingen bij de taak waar ze uit voortkomen.
   Verschillende doelen binnen één project blijven apart, ook als ze op dezelfde plek in het portaal komen.
4. **Tijd van een groep:** tel de regels op en rond daarna pas af, niet per regel. Stukken met een gat ertussen mogen samen in één
   groep; het gat telt niet mee.
5. **Gaten** van 30 minuten of meer, en de tijd na de laatste regel, komen in "Gaten en vragen". Alles in één keer vragen.
6. **Twijfel** over een groep: kies, en noem de andere mogelijkheid in één zin. Dan kan Losseny verbeteren.

## 2a. Indelen voor het portaal

- **Alleen volwaardige taken** (besluit Losseny, 8 december 2026: "dingen zoals een merge hoeven niet. moeten
  volwaardige taken zijn"). Een regel is een inhoudelijke taak: een klus bij een klant, een mail opstellen, een
  onderzoek, een verkenning, een overleg. **Geen eigen regel** voor kleine handelingen zoals een merge, een commit,
  "verstuur maar", een bestand verplaatsen, of een korte losse vraag. Hoort zo'n handeling bij een taak, dan valt de tijd
  onder die taak; staat hij los (bijvoorbeeld een merge laat op de avond), dan valt hij weg.
- Maak per **groep** uit het log één regel. Beslaat een groep meerdere delen van de dag, dan is dat nog steeds één regel.
- **Koppelen:** haal met `mijn_projecten` de projecten en taken op waarop Losseny mag schrijven (met `project_id` en
  `taak_id`). Kies per regel de beste plek: een ticket (bijvoorbeeld SER-849 Sherpa), een projecttaak, of het interne
  project. Past niets: zeg dat, en stel voor waar het heen kan.
- **Afronden:** op kwartieren, naar boven (*voorstel* Claude; Losseny kan anders besluiten).
- **Gaten:** werk dat buiten de chat gebeurde, of tijd die niet uit een bron blijkt (vergaderingen, bellen, reistijd):
  **vragen**, niet schatten. Schrijf er "gevraagd" bij in het voorstel.
- **Omschrijving:** kort en zakelijk, zonder wachtwoorden, IP-adressen of klantgegevens die niet in het portaal horen.

## 3. Voorstel aan Losseny

De tabel "Gegroepeerd" uit het dagbestand, met de tijden uit het log erbij, zodat hij kan zien waar de duur vandaan komt:

| Taak | Uit het log | Samen | Voor het portaal | Waarop (project, taak) | Omschrijving |
|---|---|---|---|---|---|

Daaronder: het totaal, wat er al in het portaal stond, wat eruit is gelaten (privé), en de vragen over de gaten.
Vraag: "Klopt dit? Dan zet ik het in het portaal."

## 4. Schrijven (alleen na akkoord)

- Per regel `uren_schrijven` met het `project_id` en `taak_id` (of het ticket) uit stap 2. Bestaat er al een regel die
  moet veranderen: `uur_wijzigen`.
- Daarna `mijn_week_lezen` om te controleren dat het er goed staat, en dat terugmelden.
- Herinner Losseny dat hij de week zelf indient in de Uren-app.

## 5. Vastleggen

- De **status** van het dagbestand: "in het portaal (<datum>)", met wat Losseny veranderde aan het voorstel.
- Een korte regel in het logboek van de weekplanning: welke dag, het totaal, en dat het in het portaal staat (niet
  ingediend).
- **De dagafsluiting** voor die dag in de weekplanning invullen of bijwerken (skill `weekplanning`, §4a): per geplande taak
  gedaan, deels of niet gedaan, waarom niet (*voorstel* tot Losseny bevestigt), en "Ongepland gedaan" uit de urenregels die
  niet in de planning stonden.
- Commit met "Uren <dag>".

## Deze skill verbeteren

Verbetert Losseny een groep, een duur of een omschrijving, zet dat dan hier neer: letterlijk, met datum. Komt dezelfde verbetering
terug, maak er dan een regel van in §2 en haal "voorstel" weg zodra hij de regel bevestigt.

| Datum | Wat Losseny zei | Wat er nu geldt |
|---|---|---|
| 21 december 2026 | *"je moet het ook als taken in de portaal"* en *"herinner dit voor de volgende keer"* | Werk zonder ticket of taak krijgt ook een projecttaak in het portaal (eigenaar Losseny, status klaar als het af is). Volgorde: eerst `taak_aanmaken`, dan `uren_schrijven` met het veld `taak`; achteraf koppelen kan niet. De taken staan in het voorstel, voor het akkoord |
| 21 december 2026 | *"maak iets meer taken, dat kan nog wel en de taken blijven nog volwaardig"* en *"maak er meer volwaardige taken aan de hand van de dingen die ik heb gedaan om het uit te zoeken"* | Liever een regel per ding dat hij deed (onderzocht, gezet, gemaild, gesloten) dan één regel per ticket; een regel is minstens een kwartier |
| 21 december 2026 | *"de onderzoek zelf was programmeer werk"* | Onderzoek in code of in een database gaat op de taak Programming, niet op Project Management. Bestaat Programming niet op het klantproject, dan op "DZT Intern - Neryx" als het werk in Neryx zat (*voorstel* Claude) |
| 21 december 2026 | *"nee verdeel het over de gaten"* (over werk op zondag) | Werk in het weekend komt op een werkdag, met de dag waarop het gedaan is in de omschrijving |

## Logboek

- **8 december 2026** (Losseny vroeg; Claude schreef): eerste versie.
- **17 december 2026** (Losseny: *"laten we eerst de skill afronden en echt in praktijk geef ik wel feedback"*; Claude schreef): log per dag,
  groeperen en het script met `--log`.
- **17 december 2026** (Losseny: *"log wel automatisch"*; Claude deed het): Stop-hook met het ruwe log per dag; 1 tot en met 16 december 2026
  aangevuld uit de chats.
- **21 december 2026** (Losseny gaf feedback bij de uren van 16 tot en met 21 december; Claude schreef): vier regels in "Deze skill verbeteren".
