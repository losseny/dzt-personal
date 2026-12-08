---
name: uren-van-de-dag
description: Zoek uit wat Losseny op een dag heeft gedaan en maak er een urenvoorstel van voor het DZT-portaal. Gebruik dit als Losseny vraagt "wat heb ik vandaag/gisteren gedaan", "maak mijn uren", "schrijf mijn uren voor <dag>", of de uren van een week wil bijwerken. Haalt de dag uit de transcripties van de chats met Claude, commits, verstuurde mail, het portaal en de weekplanning, koppelt elk blok aan een project of ticket, en schrijft pas na akkoord.
---

# Uren van de dag

Volg altijd `CLAUDE.md` (herkomstregel, geen emoji's, geheimen). Doel: per dag een urenvoorstel waarin elke regel zegt
**hoe lang**, **waarop** (project, taak of ticket) en **waar het uit blijkt**. Er wordt niets in het portaal gezet zonder
akkoord van Losseny, en het **indienen** van de week doet hij zelf in de Uren-app.

## 1. Verzamelen (alles van die ene dag, Nederlandse tijd)

1. **Chats met Claude** (de ruggengraat: hier staan de tijden):
   ```bash
   python3 -I .claude/skills/uren-van-de-dag/scripts/dag-uit-transcripties.py JJJJ-MM-DD
   ```
   Het script leest `~/.claude/projects/*/*.jsonl`, toont de berichten van Losseny met tijd, map en chattitel, en groepeert
   ze in blokken (nieuw blok na 30 minuten stilte; aan te passen met `--pauze`). Alleen lezen.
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

## 2. Indelen

- **Alleen volwaardige taken** (besluit Losseny, 8 december 2026: "dingen zoals een merge hoeven niet. moeten
  volwaardige taken zijn"). Een regel is een inhoudelijke taak: een klus bij een klant, een mail opstellen, een
  onderzoek, een verkenning, een overleg. **Geen eigen regel** voor kleine handelingen zoals een merge, een commit,
  "verstuur maar", een bestand verplaatsen, of een korte losse vraag. Hoort zo'n handeling bij een taak, dan valt de tijd
  onder die taak; staat hij los (bijvoorbeeld een merge laat op de avond), dan valt hij weg.
- Maak per blok één of meer **regels**: begin, eind, taak. Splits een blok als de taak duidelijk wisselt
  (bijvoorbeeld WBSO, daarna Sherpa).
- **Koppelen:** haal met `mijn_projecten` de projecten en taken op waarop Losseny mag schrijven (met `project_id` en
  `taak_id`). Kies per regel de beste plek: een ticket (bijvoorbeeld SER-849 Sherpa), een projecttaak, of het interne
  project. Past niets: zeg dat, en stel voor waar het heen kan.
- **Afronden:** op kwartieren, naar boven (*voorstel* Claude; Losseny kan anders besluiten).
- **Gaten:** werk dat buiten de chat gebeurde, of tijd die niet uit een bron blijkt (vergaderingen, bellen, reistijd):
  **vragen**, niet schatten. Schrijf er "gevraagd" bij in het voorstel.
- **Omschrijving:** kort en zakelijk, zonder wachtwoorden, IP-adressen of klantgegevens die niet in het portaal horen.

## 3. Voorstel aan Losseny

Eén tabel per dag:

| Van | Tot | Duur | Waarop (project, taak of ticket) | Omschrijving | Bron |
|---|---|---|---|---|---|

Daaronder: het totaal, wat er al in het portaal stond, wat eruit is gelaten (privé), en de vragen over de gaten.
Vraag: "Klopt dit? Dan zet ik het in het portaal."

## 4. Schrijven (alleen na akkoord)

- Per regel `uren_schrijven` met het `project_id` en `taak_id` (of het ticket) uit stap 2. Bestaat er al een regel die
  moet veranderen: `uur_wijzigen`.
- Daarna `mijn_week_lezen` om te controleren dat het er goed staat, en dat terugmelden.
- Herinner Losseny dat hij de week zelf indient in de Uren-app.

## 5. Vastleggen

- Een korte regel in het logboek van de weekplanning: welke dag, het totaal, en dat het in het portaal staat (niet
  ingediend).
- **De dagafsluiting** voor die dag in de weekplanning invullen of bijwerken (skill `weekplanning`, §4a): per geplande taak
  gedaan, deels of niet gedaan, waarom niet (*voorstel* tot Losseny bevestigt), en "Ongepland gedaan" uit de urenregels die
  niet in de planning stonden.
- Commit met "Uren <dag>".
