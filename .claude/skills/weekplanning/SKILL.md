---
name: weekplanning
description: Stel de weekplanning van Losseny op in dzt-personal. Gebruik dit als Losseny vraagt om een planning voor (komende) week, "wat moet ik deze week doen", of de planning wil bijwerken. Haalt toezeggingen uit verstuurde mail, vragen uit de inbox, taken en deadlines uit het DZT-portaal en de dossiers per klant, en deelt ze in per dag in planning/JJJJ/<maand>/planning-week-NN.md.
---

# Weekplanning

Volg altijd `CLAUDE.md` (herkomstregel, geen emoji's, absolute datums, geheimen). Doel: één bestand per week waarin elk
blok zegt **wat**, **wanneer** en **waar het vandaan komt** (toezegging, vraag van iemand, ticket).

## 1. Verzamelen (eerst alles, dan pas plannen)

Bepaal de week (maandag tot en met vrijdag) en het ISO-weeknummer. Haal daarna op:

1. **Eigen toezeggingen:** Gmail `in:sent` vanaf ongeveer tien dagen terug. Zoek zinnen als "pak ik ... op", "doe ik
   als eerste", "laat ik je weten", "kijk ik na", "dit weekend". Elke toezegging met datum en mail (onderwerp, datum).
2. **Vragen aan Losseny:** de inbox van dezelfde periode, vooral van Dennie. Lees antwoorden op Losseny's eigen mails
   helemaal: daar staan vaak nieuwe opdrachten in ("Wat ik van je vraag", "zet jij ...").
3. **Het portaal:** `mijn_werk` (tickets, projecttaken, dev-items, deadlines, "wacht"). Open elk ticket met een deadline
   in de week met `werk_lezen` om te zien wat er echt gevraagd wordt.
4. **De dossiers:** `klanten/acties-klanten.md`, de open acties in `klanten/<klant>/<klant>.md`, en de vorige weekplanning in
   `planning/` (wat schoof door).
5. **De prioriteiten:** `planning/prioriteiten.md`; begin met de bovenste taken met "Start: ja" (skill `prioriteiten`).
6. **Vaste afspraken:** trainingen, overleggen, bezoeken, vrije dagen. Uit mail en dossiers, maar **altijd bij Losseny
   nagaan** voordat je ze inplant: een afspraak in een oud bestand kan vervallen zijn (zo bleek KNHS op 8 december 2026
   niet meer te gelden).

Vraag Losseny bij twijfel over een vast punt; gok niet.

## 2. Indelen

- **Monk-modus:** twee blokken van minstens 4 uur voor Neryx, bij voorkeur 's ochtends (Dennie, 5 december 2026).
- **Deadlines eerst**, dan toezeggingen met een genoemde dag ("maandag 7 december"), dan de rest.
- **Klantcontact** op een tijd die past bij de klant (schepen in de VS: vanaf ongeveer 15:00).
- **Ingrepen bij klanten:** niet op vrijdagmiddag (Dennie, 3 december 2026). Eerst verkennen zonder iets te veranderen;
  een back-up vlak vóór de eerste echte handeling (besluit Losseny, 6 december 2026).
- Houd per dag ruimte over; zet niet elke minuut vol. Een vrij blok mag.
- Wat niet past: onder "Niet deze week", met de reden.
- Hangen dingen niet samen (een training die los staat van een klus), koppel ze dan niet.

## 3. Vastleggen

Bestand: `planning/JJJJ/<maand>/planning-week-NN.md` (maand in kleine letters, bijvoorbeeld `december`). Opbouw:

1. Kop: titel met de data, "Opgesteld door", "Stand: voorstel".
2. **Bronnen:** een lijst M1, M2, ... met elke gebruikte mail (onderwerp, datum, van wie), plus "Portaal: `mijn_werk` op
   <datum>" en "Gezegd door Losseny, <datum>: ...".
3. **Wat vaststaat:** tabel met vaste punten en deadlines, met bron.
4. **Per dag:** per dag een tabel `| Tijd | Wat | Toezegging of vraag |`. De laatste kolom noemt de bron (M-nummer,
   ticketsleutel, "besluit Losseny, datum").
5. **Niet deze week**, **Nog op te helderen** (genummerd, met aan wie), **Logboek**.

Links naar dossiers relatief (`../../../klanten/my-sherpa/my-sherpa.md`). Wijzigt de planning een dossier (bijvoorbeeld een
andere datum voor een klus), werk dat dossier ook bij met een logboekregel.

## 4. Controleren en melden

1. De controles uit `CLAUDE.md` §10 (links, emoji's).
2. Commit: `git add` van de gewijzigde bestanden, boodschap "Planning week NN".
3. Antwoord aan Losseny: de week als korte tabel per dag, de vragen die nog openstaan, en waar het bestand staat.

## 4a. Dagafsluiting (elke werkdag)

*Besluit Losseny, 8 december 2026:* "een planning maken maar dan ook bijzetten wat er die dag is gedaan zodat we weten wat
open is en nog niet gedaan is ... en waarom niet".

Onder elke dag in het weekbestand een blok **"Dagafsluiting <dag>"**:

| Gepland | Stand | Waarom niet / volgende stap |
|---|---|---|

- **Stand:** `gedaan`, `deels` (met wat wel), of `niet gedaan`. Altijd met de bron: verstuurde mail (tijd), commit,
  chat, ticket of de uren in het portaal. Geen bron: `[onbekend]`, en vragen.
- **Waarom niet:** wat Losseny zegt, letterlijk. Leidt Claude het af (bijvoorbeeld "TeamViewer was geblokkeerd"), dan als
  *voorstel* tot Losseny het bevestigt. Staat er een **toezegging aan iemand** achter een taak die niet is gehaald, zet dat
  vet erbij en stel voor wie het moet weten.
- **Volgende stap:** naar welke dag het schuift, of dat het vervalt (met waarom).
- Daaronder **"Ongepland gedaan"**: werk dat niet in de planning stond, met de tijd uit de uren.

Bijstellen van een volgende dag gebeurt boven de oorspronkelijke tabel, als blok "Bijgesteld op <datum>" (*voorstel* tot
Losseny het besluit). De oorspronkelijke tabel blijft staan, zodat te zien is wat het plan was.

De dagafsluiting kan samen met de skill `uren-van-de-dag`: die reconstrueert de dag al.

## 5. Bijwerken tijdens de week

Correcties van Losseny ("dat hoeft niet maandag", "ik ga niet naar X") direct verwerken: oude tekst ~~doorstrepen~~ waar
het een besluit was, het nieuwe als "besluit Losseny, datum", een logboekregel, en dezelfde wijziging in het betrokken
dossier.
