---
name: mails-ophalen
description: Haal de mailbox van Losseny binnen en geef elke mail een uitkomst. Gebruik dit bij "haal mijn mails binnen", "haal mijn mails weer op", "wat is er binnengekomen", "check mijn mail van deze week". Legt elke werkmail letterlijk vast in de juiste map van dzt-personal, kijkt of het in het portaal op zijn naam staat, en bepaalt per mail reageren, taak voor later of geen actie. Voor één geplakte mail of één ticket is er verwerk-klantbron.
---

# Mails ophalen

Volg altijd `CLAUDE.md`. Vastleggen is niet het doel: elke mail krijgt een **uitkomst**. Losseny, 15 december 2026: *"je moet
mails niet alleen vast leggen het doel is ook om erop te reageren en als er niet gelijk op gereageerd kan worden moet het
als taak worden opgeslagen voor later"*.

## Stappen

1. **Vanaf wanneer?** Het nieuwste bestand in `planning/mail-overzicht/` zegt tot welk moment de mail is opgehaald. Noemt Losseny
   een periode, dan geldt die.
2. **Ophalen:** Gmail `search_threads` op de inbox én `in:sent` (waar heeft Losseny al op gereageerd, wat zegde hij toe), daarna
   `get_thread` per draad. Reclame en automatische mail overslaan, maar wel noemen wat is overgeslagen.
3. **Vastleggen:** per mail volgens skill `verwerk-klantbron` (stap 1 tot en met 5). Waar:
   - over een klant: `klanten/<klant>/mail/`;
   - over een intern onderwerp: `intern/<onderwerp>/mail/`, of `intern/tools/<tool>/mail/`;
   - over een eigen project (Neryx, portaal, huisstijl, ...): `development/<project>/mail/`; over de WBSO: `wbso/mail/`;
   - anders: `intern/mail/`.
   Een nieuw bericht in een draad die al vastligt, komt in het bestaande bestand als dat kan, anders met een link naar het eerste.
3b. **Lees elke mail helemaal, ook als je hem alleen vastlegt** (Losseny, 24 december 2026: *"je moet echt beter opletten"*). Per mail nakijken en
   in het overzicht zetten:
   - **elke termijn in de tekst of een tabel**, ook "vóór 11 december" bij een stuk in een lijst; is die voorbij, zeg dat met nadruk ("te laat
     sinds …"). Aanleiding: de stukken van Edwin voor HVC (check vóór 11 december) bleven van 15 tot 23 december liggen;
   - **elke vraag**, ook in een mail die aan een ander gericht is, als Losseny in cc staat en het zijn werk raakt. Aanleiding: Jona vroeg Barry op
     21 december al naar de bevestiging van Chanel; Claude zag het niet en liet Losseny Jona vragen om iets wat al gedaan was;
   - **elke bijlage**: openen, of uitdrukkelijk als taak zetten ("bijlage nog nakijken"). Aanleiding: de kopie van de ingediende WBSO-aanvraag bleef
     ongeopend.
   Een mail met een termijn, een vraag of een bijlage is nooit alleen "ter informatie". Voordat je een collega iets vraagt: kijk of hij het al deed.
4. **Portaal:** staat het gevraagde op naam van Losseny (`mijn_werk`, `werk_zoeken`)? Niet nagekeken: zeg dat.
5. **Uitkomst per mail:**
   - **reageren:** vraag Losseny wat hij wil zeggen, als dat nog niet bekend is; concept met skill `schrijf-mail`;
   - **taak voor later:** in de weekplanning of het dossier, met de termijn uit de mail;
   - **geen actie:** alleen als er niets gevraagd wordt, met de reden.
   De uitkomst is een *voorstel* tot Losseny het besluit.
6. **Overzicht:** `planning/mail-overzicht/mail-overzicht-JJJJ-MM-DD.md`, met tot welk moment is opgehaald, "Gevraagd aan Losseny",
   "Ter informatie", "Tegenstrijdig of onduidelijk" en een logboek. Voorbeeld:
   `planning/mail-overzicht/mail-overzicht-2026-12-15.md`.
7. **Label in Gmail** (besluit Losseny, 24 december 2026: *"met label vastgelegd"*). Staat een draad letterlijk in dzt-personal, zet dan het
   label **Vastgelegd** erop (`label_thread`, het label heet "Vastgelegd"; label-id op 24 december 2026: `Label_1`). Is de mail ook
   afgehandeld (beantwoord, of geen actie), zet hem dan op gelezen (`unlabel_thread` met `UNREAD`). Staat er nog iets open (een vraag,
   een termijn, een bijlage die niet is gelezen): alleen het label, en laat hem ongelezen. Zet nooit een mail terug op ongelezen die
   Losseny zelf al las. Controleer na afloop met `label:Vastgelegd is:unread` en noem in het antwoord hoeveel er zijn gelabeld en
   hoeveel er op gelezen zijn gezet.
8. **Controleren en committen** (`CLAUDE.md` §9 en §10).

## Antwoord aan Losseny

Eén tabel, dringendste eerst: mail, wat er gevraagd wordt, termijn, uitkomst. Daaronder alleen de vragen die hij moet beantwoorden.
Niets versturen zonder zijn akkoord.

## Mails een voor een bespreken

De hele werkwijze staat in skill `mails-bespreken`. Kort:


- **Vertel eerst wat er in de mail staat**, daarna pas wat Losseny moet antwoorden of beslissen: van wie, waarom de mail er is, de inhoud per
  onderdeel en wat er gevraagd wordt. Losseny, 17 december 2026: *"Als we mails bespreken wil ik ook weten wat de mail inhoud en niet alleen
  wat mijn antwooden zijn"*. Ga er niet van uit dat Losseny de mail al heeft gelezen.
- Een mail per keer; daarna de volgende.
- Wat Losseny alleen tussen ons wil houden ("dit is ons"), komt als taak in dzt-personal en niet in de mail.

## Logboek

- **24 december 2026** (Losseny: *"let hier echt veel beter op zoals met die hvc mail dat veel eerder gestuurd moest worden"*): stap 3b, elke mail helemaal lezen (termijnen, vragen, bijlagen).
- **24 december 2026** (besluit Losseny: *"met label vastgelegd"*, op het voorstel van Claude om afgehandelde mails op gelezen te zetten): stap 7, het label Vastgelegd en op gelezen zetten.
