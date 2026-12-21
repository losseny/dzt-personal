# SCH-27 Snel een ticket maken

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een venster Nieuw ticket met de keuze bij een klant of project of intern, een titel, een korte omschrijving, optioneel een naam en een deadline. Te openen vanaf Home en vanuit het zoekvenster met de getypte tekst als titel.
- **Stand in v1:** aan; geen flag. De functie `dztTicket` staat op elke pagina met `dzt-schil.js` (`dzt-schil.js:515`); de regel + Ticket maken in het zoekvenster bestaat alleen op het portaal (`dzt-schil.js:1148`). `[gecontroleerd]`.
- **Wie:** de regel in het zoekvenster: wie het recht `werk.gebruiken` heeft (`dzt-schil.js:1148`). De server keurt opnieuw.
- **Schermen:** de `dialog` Nieuw ticket (`dzt-schil.js:551`); aangeroepen vanuit `portaal/portaal.js` en vanuit het zoekvenster (`dzt-schil.js:1150`).
- **Routes, functie of taak:** `GET /api/lijsten` en `GET /api/werk?filter=mijn` voor klanten, projecten en het team (`dzt-schil.js:518`); `POST /api/werk` (`dzt-schil.js:559-560`; module service). `window.dztTicket({ titel, klant_id, project_id })` (`dzt-schil.js:515-569`).
- **Regels:** de keuzelijst bevat actieve klanten en actieve projecten met een klant, plus de voorgekozen klant of het voorgekozen project (`dzt-schil.js:520-521`). Bij een klant of project moet de keuze uit de lijst komen (`dzt-schil.js:557-558`); intern gaat zonder klant (`dzt-schil.js:557`). Niemand gekozen staat in de lijst als Niemand (Triage) (`dzt-schil.js:532`). De titel is ten hoogste 500 tekens, de omschrijving ten hoogste 100000 (`dzt-schil.js:529`, `dzt-schil.js:531`). De deadline kan niet voor vandaag in Nederland liggen (`dzt-schil.js:533`). De titel gaat zonder de herkende tags naar de server (`dzt-schil.js:559`; zie SCH-28). Na het maken toont een melding de sleutel met een knop Open naar `/werk#<sleutel>` (`dzt-schil.js:562`). In het zoekvenster gaat de beste treffer mee als die een project of klant is (`dzt-schil.js:1150`, `dzt-schil.js:1217`); zonder Vraag DZT en zonder treffers maakt Enter het ticket (`dzt-schil.js:1251`). De voorbeeldtekst in het titelveld noemt een voornaam (`dzt-schil.js:529`, namen niet overgenomen).
- **Gegevens:** geen eigen tabel; het ticket staat bij de module service.
- **Toets:** geen toets gevonden voor het venster (gezocht op `dztTicket`); de snelle invoer is wel getoetst (SCH-28).
- **Zekerheid:** `[gecontroleerd]` voor het scherm; `POST /api/werk` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `window.dztTicket` | `dzt-schil.js:515` |
| `ticketKnop`, `maakTicket` | `dzt-schil.js:1148`, `dzt-schil.js:1150` |
