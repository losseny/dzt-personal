---
name: verwerk-klantbron
description: Verwerk een mail, ticket, WhatsApp-bericht of geplakte tekst over een klant of klus in dzt-personal. Gebruik dit als Losseny een tekst plakt ("ik kreeg dit van Dennie", "verwerk dit", "nog wat context voor <klant>"), een ticketsleutel noemt (SER-..., PRO-...), of vraagt één mail op te halen. Voor de hele mailbox: skill mails-ophalen. Slaat de bron letterlijk op in de map van de klant en werkt het dossier bij met herkomst.
---

# Verwerk een klantbron

Volg altijd `CLAUDE.md` (herkomstregel, geen emoji's, niets weggooien, geheimen).

## Stappen

1. **Klant en map bepalen.** Welke klant of klus is het? Bestaande map gebruiken; nieuwe map alleen met een korte naam in
   kleine letters, en noem dat in het antwoord. Gaat het over een eigen project (Neryx,
   portaal, ...): `development/<project>/`. Hoort het bij geen klant: de map van het
   onderwerp in `intern/<onderwerp>/` (zie `INDEX.md`), anders `intern/mail/` of `intern/overleg/`.

2. **Ophalen** als Losseny alleen verwijst:
   - mail: Gmail `search_threads`, daarna `get_thread` (de hele thread, ook het antwoord van Losseny zelf);
   - ticket of projecttaak: DZT `werk_lezen` (met de opmerkingen en de kennissuggesties).

3. **Geheimen eruit** vóór het opslaan: wachtwoorden, TeamViewer-gegevens, tokens, agendalinks met token vervangen door
   `[geheim weggelaten]`. Vermeld in de kop dat er iets is weggelaten.

4. **Letterlijk opslaan**:
   - mail: `klanten/<klant>/mail/JJJJ-MM-DD-onderwerp.md` (datum van de mail);
   - ticket: `klanten/<klant>/JJJJ-MM-DD-<sleutel>-onderwerp.md`;
   - WhatsApp, geplakte tekst, overig: `klanten/<klant>/bronnen/JJJJ-MM-DD-onderwerp.md`.

   Kop met deze velden (onbekend = `[onbekend]`):
   - **Wat het is**
   - **Van / aan / cc** (bij een ticket: wie het maakte en aan wie het is toegewezen)
   - **Datum en tijd** (Nederlandse tijd; bij Gmail en het portaal ook UTC)
   - **Waar het origineel staat** (Gmail-onderwerp en thread-id, ticketsleutel, kanaal)
   - **Bijlagen**
   - **Opgehaald door** of **Aangeleverd door**, met datum
   - **Verwant** (andere bestanden over hetzelfde, en waarin ze verschillen)
   - **Waarom het hier staat**

   Dan de tekst **ongewijzigd** (ook taalfouten). Handtekeningen en geciteerde eerdere mails die al vastliggen mogen weg,
   met een regel dat ze zijn weggelaten.

5. **Beweringen eruit halen** en indelen: wat er gevraagd wordt (aan wie, wanneer), besluiten (wie), feiten, en wat
   tegenstrijdig is met eerdere bronnen of met het portaal (bijvoorbeeld: het ticket zegt deadline dinsdag, het overleg zegt
   "niet per se deze week"). Tegenstrijdigheden altijd melden.

6. **Is het een taak van Losseny?** Nagaan in het portaal (`mijn_werk` of `werk_lezen`): staat het op zijn naam? Zo niet,
   zeg dat erbij.

7. **Dossier bijwerken** (`klanten/<klant>/<klant>.md`; bestaat het niet, maak het met
   `_sjablonen/klantdossier.md` en laat lege secties weg):
   - wat er nieuw is, met de bron als relatieve link en wie/wanneer;
   - nieuwe vragen en acties (met eigenaar en datum);
   - een logboekregel (in `logboek.md` als het dossier is opgesplitst, anders onderaan het dossier);
   - de regel **"Stand"** bovenaan, als die door deze bron verandert.
   Is het dossier opgesplitst, zet het nieuwe dan in het bestand van dat onderwerp, niet in het hoofdbestand. Een nieuwe map of
   een nieuw dossier komt in `INDEX.md`.
   Bij een nieuwe klus ook **de kern van de opdracht** in een paar zinnen: wat moet er gebeuren, wat mag niet misgaan, en
   wat het ticket anders noemt dan het werk echt is.
   Nieuwe acties ook in `klanten/acties-klanten.md`; raakt het de lopende week, ook de weekplanning in `planning/`.

8. **Controleren en committen:** `python3 -I scripts/ticket-index.py` als er een ticket in voorkomt, de controles uit `CLAUDE.md` §10, `git diff --cached` nalopen op geheimen, dan commit
   met een korte boodschap ("<klant>: <onderwerp>").

9. **Antwoord aan Losseny:** wat er gevraagd wordt en door wie, of het op zijn naam staat, wat nieuw of tegenstrijdig is,
   wat er nog [onbekend] is, en waar het staat.
