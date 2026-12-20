# URN-15 Beoordelen: de lijst van ingediende weken

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van de weken die op goedkeuring wachten en de overige weken van de laatste periode, met uren, norm en verschil; een tik opent de week van die medewerker. In het menu staat een teller.
- **Stand in v1:** doorgestuurd: `beoordelen` opent `/urenapp#rapport` (`app.js:122`, `app.js:389-390`); `app.dztechnologies.dev` stuurt de eigenaar altijd en een ander zonder eigen Google-sessie naar het portaal, alleen met verbinding en een lege wachtrij (`app.js:129-143`, `app.js:6478`). De route erachter is aan (URN-06). `[gecontroleerd]`.
- **Wie:** `uur.goedkeuren` (menu-item, `app.js:249`).
- **Schermen:** Command `#beoordelen` (`app.js:1587-1604`); teller (`app.js:343-344`); op het portaal stuurt het door naar `/urenapp#rapport` (`app.js:121-122`).
- **Routes, functie of taak:** `GET /api/weken?gebruiker=alle` (URN-06).
- **Regels:** het scherm vraagt de weken van zeven weken terug tot de maandag van deze week (`app.js:1588-1589`); een eigen week toont de tekst dat een ander goedkeurt, behalve bij de eigenaar (`app.js:1595`). Het Kantoor leest wachtende weken met `teBeoordelen` (`uren.mjs:1058-1061`).
- **Gegevens:** leest `uur_week`, `gebruiker`.
- **Toets:** geen toets van het scherm gevonden; de route zit in `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `toonBeoordelen`, `TELLERS`, `teBeoordelen` | `app.js:1587`, `app.js:338`, `uren.mjs:1058` |
