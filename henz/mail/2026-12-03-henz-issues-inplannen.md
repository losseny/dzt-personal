# Henz — Henz issues (even inplannen om op te pakken) (3 december 2026)

- **Wat het is:** mail van Dennie Zaad aan het team over "flapping" issues bij Henz, met een analyse en een voorgestelde aanpak.
- **Van / aan / cc:** van Dennie Zaad; aan Jona Van der Kroon, Mahir Ezmar, Losseny Diaby en Jakub Wieczorek; geen cc.
- **Datum en tijd:** donderdag 3 december 2026, 13:40 (Nederlandse tijd; in Gmail 12:40 UTC).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Henz issues (even inplannen om op te pakken)", thread-id `1a23bebe9c8cca10`.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude (agent), op verzoek van Losseny, 4 december 2026.
- **Verwant bestand:** [../2026-12-03-ser-864-flapping-issues.md](../2026-12-03-ser-864-flapping-issues.md): ticket SER-864, gemaakt op 3 december 2026 om 13:34, zes minuten vóór deze mail, met bijna dezelfde tekst. Verschillen:
  - Ticket: "De overige Henz-meldingen, waaronder RAM-gebruik, afzonderlijke metadata-uitval, MessageSecurityException en Windows-updates, worden los hiervan behandeld." Mail: dezelfde meldingen "kan je meteen even meenemen". De mail zegt dus het omgekeerde van het ticket.
  - Alleen in de mail: de aanhef "Hey Team,", de zin "Ik wil even kijken waarom Henz zoveel meldingen geeft, is niet nodig." en de link naar het portaal.
  - Het ticket is toegewezen aan Losseny; de mail is aan vier mensen gericht en noemt geen naam.

## De mail (letterlijk)

Regelafbrekingen van de platte-tekstweergave zijn samengevoegd; de woorden zijn niet gewijzigd.

> Hey Team,
>
> Bij henz zijn wat "flapping" issues, kan ook een neryx fout zijn maar wel goed om even te checken / in te plannen:
>
> De 19 meldingen rondom de terugkerende camera- en opnameproblemen bij Henz, van 17 november t/m 3 december, worden gebundeld onder SER-1727.
>
> *Bevindingen*
>
> Er zijn twee verschillende patronen zichtbaar:
>
> *1. Continu starten en stoppen van opnames*
>
> - Met name camera’s 76 (Paardenstal 3), 25 (Straat), 32 (Binnen rechts), 20 (Poort), 16 (Woning) en 77 (Oprit woning).
> - First Mate constateert dat opnames iedere 25–30 seconden starten en stoppen, terwijl de camera’s bereikbaar blijven.
> - Vermoedelijk wordt dit veroorzaakt door de regel ‘Intruder Human - Recording’, in combinatie met de Panasonic Metadata 1-stream.
> - Dit lijkt ook verband te houden met de grote hoeveelheid gegenereerde bookmarks.
>
> *2. Kortstondige communicatieproblemen*
>
> - Bij meerdere camera’s vallen zowel de camera als de Metadata 1-stream kortstondig weg.
> - Mogelijke oorzaken zijn PoE, bekabeling, switchpoorten, firmware of de Panasonic-metadatastream zelf.
>
> *Voorgestelde aanpak*
>
> - Controleren van de recording rules en post-buffer in de Management Client.
> - Analyseren van de Recording Server-logs op communicatiefouten.
> - Controleren van de tijdlijn in de Smart Client op daadwerkelijke opnamegaten.
> - Indien de bevindingen dit ondersteunen, de post-buffer of stopvertraging verlengen.
> - Controleren of Metadata 1 op alle betreffende camera’s noodzakelijk is.
>
> In eerste instantie voeren we uitsluitend controles uit, zonder configuratiewijzigingen. De opnames mogen niet worden uitgeschakeld.
>
> De overige Henz-meldingen, waaronder RAM-gebruik, afzonderlijke metadata-uitval, MessageSecurityException en Windows-updates, kan je meteen even meenemen.
>
> Ik wil even kijken waarom Henz zoveel meldingen geeft, is niet nodig.
>
> https://portal.dztechnologies.dev/werk?naar=klant%2F33
>
> With kind regards,
>
> [handtekening weggelaten]

## Wat er gevraagd wordt (samenvatting door Claude, geen deel van de mail)

- **Losseny is een van de vier geadresseerden (Aan);** de mail is aan "Team" gericht en wijst niemand bij naam aan. Volgens het portaal staat het bijbehorende ticket SER-864 op naam van Losseny (zie het verwante bestand); dat staat niet in de mail.
- Gevraagd: de flapping-issues bij Henz controleren en inplannen ("wel goed om even te checken / in te plannen"), volgens de voorgestelde aanpak, eerst alleen controles: "In eerste instantie voeren we uitsluitend controles uit, zonder configuratiewijzigingen. De opnames mogen niet worden uitgeschakeld."
- Daarbij de overige Henz-meldingen meenemen: "kan je meteen even meenemen".
- Dennie wil weten waarom Henz zoveel meldingen geeft: "Ik wil even kijken waarom Henz zoveel meldingen geeft, is niet nodig."
- **Deadline:** staat niet in de mail (het ticket SER-864 heeft als deadline 8 december 2026).
- **Nummers:** SER-1727 (bundeling van de 19 meldingen; of dat nummer klopt is onzeker, zie het verwante bestand). SER-864 wordt in de mail niet genoemd. Klant: Henz (klant 33 in de portaallink).
