# Henz B.V. — ticket SER-864 "Flapping Issues" (3 december 2026)

- **Wat het is:** de omschrijving van ticket SER-864, letterlijk overgenomen. Er staan geen opmerkingen bij het ticket;
  de opdracht zit in de omschrijving.
- **Afzender:** het ticket is gemaakt en hernoemd door Dennie Zaad (volgens het portaal: taak van Dennie aan Losseny).
  De eerste zin leest als een bericht van Dennie; het vervolg leest als een geplakte analyse. Wie die analyse schreef,
  staat er niet bij.
- **Datum van het origineel:** 3 december 2026, 13:34 (Nederlandse tijd; in het portaal 12:34 UTC).
- **Waar het origineel staat:** DZT Portal, ticket SER-864 ("Flapping Issues"), klant Henz B.V.
- **Opgehaald door:** Claude, via de DZT-koppeling, op verzoek van Losseny, 4 december 2026.
- **Waarom het hier staat:** het ticket is aan Losseny toegewezen; dit is de opdracht.

## Het ticket op 4 december 2026

| Veld | Waarde |
|---|---|
| Ticket | SER-864 |
| Titel | Flapping Issues |
| Klant | Henz B.V. (Care-klant) |
| Toegewezen aan | Losseny |
| Status | todo |
| Prioriteit | 2 |
| Deadline | 8 december 2026 |
| Geboekte uren | 0 |
| Gemaakt | 3 december 2026, 13:34 |

## Omschrijving (letterlijk, zoals in het portaal: zonder witregels)

> Bij henz zijn wat "flapping" issues, kan ook een neryx fout zijn maar wel goed om even te checken / in te plannen:
> De 19 meldingen rondom de terugkerende camera- en opnameproblemen bij Henz, van 17 november t/m 3 december, worden gebundeld onder SER-1727.BevindingenEr zijn twee verschillende patronen zichtbaar:1. Continu starten en stoppen van opnamesMet name camera’s 76 (Paardenstal 3), 25 (Straat), 32 (Binnen rechts), 20 (Poort), 16 (Woning) en 77 (Oprit woning).First Mate constateert dat opnames iedere 25–30 seconden starten en stoppen, terwijl de camera’s bereikbaar blijven.Vermoedelijk wordt dit veroorzaakt door de regel ‘Intruder Human - Recording’, in combinatie met de Panasonic Metadata 1-stream.Dit lijkt ook verband te houden met de grote hoeveelheid gegenereerde bookmarks.2. Kortstondige communicatieproblemenBij meerdere camera’s vallen zowel de camera als de Metadata 1-stream kortstondig weg.Mogelijke oorzaken zijn PoE, bekabeling, switchpoorten, firmware of de Panasonic-metadatastream zelf.Voorgestelde aanpakControleren van de recording rules en post-buffer in de Management Client.Analyseren van de Recording Server-logs op communicatiefouten.Controleren van de tijdlijn in de Smart Client op daadwerkelijke opnamegaten.Indien de bevindingen dit ondersteunen, de post-buffer of stopvertraging verlengen.Controleren of Metadata 1 op alle betreffende camera’s noodzakelijk is.In eerste instantie voeren we uitsluitend controles uit, zonder configuratiewijzigingen. De opnames mogen niet worden uitgeschakeld.De overige Henz-meldingen, waaronder RAM-gebruik, afzonderlijke metadata-uitval, MessageSecurityException en Windows-updates, worden los hiervan behandeld.

## Dezelfde tekst, leesbaar ingedeeld (door Claude; de woorden zijn niet gewijzigd)

**Aanleiding:** Bij henz zijn wat "flapping" issues, kan ook een neryx fout zijn maar wel goed om even te checken / in te
plannen. De 19 meldingen rondom de terugkerende camera- en opnameproblemen bij Henz, van 17 november t/m 3 december,
worden gebundeld onder SER-1727.

**Bevindingen.** Er zijn twee verschillende patronen zichtbaar:

1. **Continu starten en stoppen van opnames**
   - Met name camera's 76 (Paardenstal 3), 25 (Straat), 32 (Binnen rechts), 20 (Poort), 16 (Woning) en 77 (Oprit woning).
   - First Mate constateert dat opnames iedere 25–30 seconden starten en stoppen, terwijl de camera's bereikbaar blijven.
   - Vermoedelijk wordt dit veroorzaakt door de regel 'Intruder Human - Recording', in combinatie met de Panasonic
     Metadata 1-stream.
   - Dit lijkt ook verband te houden met de grote hoeveelheid gegenereerde bookmarks.
2. **Kortstondige communicatieproblemen**
   - Bij meerdere camera's vallen zowel de camera als de Metadata 1-stream kortstondig weg.
   - Mogelijke oorzaken zijn PoE, bekabeling, switchpoorten, firmware of de Panasonic-metadatastream zelf.

**Voorgestelde aanpak**
- Controleren van de recording rules en post-buffer in de Management Client.
- Analyseren van de Recording Server-logs op communicatiefouten.
- Controleren van de tijdlijn in de Smart Client op daadwerkelijke opnamegaten.
- Indien de bevindingen dit ondersteunen, de post-buffer of stopvertraging verlengen.
- Controleren of Metadata 1 op alle betreffende camera's noodzakelijk is.

**Grenzen:** In eerste instantie voeren we uitsluitend controles uit, zonder configuratiewijzigingen. De opnames mogen
niet worden uitgeschakeld.

**Buiten dit ticket:** De overige Henz-meldingen, waaronder RAM-gebruik, afzonderlijke metadata-uitval,
MessageSecurityException en Windows-updates, worden los hiervan behandeld.

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van het ticket)

1. Nagaan of het "flapping" echt is of een fout van Neryx (First Mate is de oude naam van Neryx).
2. Alleen controleren, niets wijzigen: de recording rules en post-buffer, de logs van de Recording Server, en de tijdlijn
   in de Smart Client op echte gaten in de opname.
3. De opnames mogen niet uit.
4. Inplannen; de deadline is 8 december 2026.

**Nog onbekend, navragen bij Dennie:**
- "SER-1727": dat nummer ligt ver boven de huidige ticketnummers (SER-864). Is het een nummer uit een ander systeem, of
  een typefout?
- Wie schreef de analyse, en op basis van welke gegevens (de 19 meldingen)?

**Kennisartikel dat het portaal voorstelt** ("Ongetest": nog niet door DZT in het veld bevestigd): "Opname springt steeds
aan en uit bij opnemen op beweging (met MessageSecurityException en BITS-meldingen)". De twee andere suggesties (Conexao
O-Insights; Smart Client inlogfout) lijken niet van toepassing.

**Verband met de roadmap** (waarneming van Claude, 4 december 2026): dit sluit aan op wat de derde zoekronde in de code
van neryx vond: Henz heeft "tientallen korte onderbrekingen per dag", een regel maakte tot 900 bookmarks per uur, en
storingen korter dan één peiling zijn voor neryx onzichtbaar. Zie `~/Projects/roadmap/wbso/technische-knelpunten.md`,
K-13, K-19 en K-22. Wat hier bij Henz wordt aangetroffen, is bruikbaar veldbewijs voor die knelpunten.
