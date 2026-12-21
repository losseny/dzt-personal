# URN-12 Timer

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één lopende timer per medewerker op een project en taak; stoppen schrijft één urenregel op de startdag; weggooien schrijft niets.
- **Stand in v1:** aan; geen flag in de code van de routes (`uren.mjs:881-910`). Het timervenster en de timerkaart horen bij Command `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45); de Uren-app gebruikt de timer via URN-33. `[gecontroleerd]`.
- **Wie:** wie een uur voor zichzelf mag schrijven (de keuring van URN-02 loopt bij start en stop).
- **Schermen:** Command (`timerVenster` op `app.js:1258-1270`, de timerkaart op `app.js:761-763`); de Uren-app gebruikt de timer via URN-33.
- **Routes, functie of taak:** `GET /api/timer` (`uren.mjs:881-883`), `POST /api/timer` met `actie` `start`, `stop` of `weg` (`uren.mjs:884-910`).
- **Regels:** een tweede start geeft 409 (`uren.mjs:887`, `uren.mjs:891-892`). Start keurt project en taak met `uurInvoer` op de dag van nu in Nederland (`uren.mjs:889`). Stop rekent de echte verstreken seconden, rondt af op minuten met een minimum van 1 (`uren.mjs:899-900`), weigert meer dan 1440 minuten (`uren.mjs:901`), schrijft de regel op de Nederlandse datum van de start met `timer_sec` (`uren.mjs:902-905`) en legt de koppeling met een werkitem vast als de timer die had (`uren.mjs:907`). Audit `timer.gestart`, `timer.weggegooid`, `uur.aangemaakt` met bron `timer` (`uren.mjs:893`, `uren.mjs:898`, `uren.mjs:908`).
- **Gegevens:** schrijft `timer`, `uur`, `werk_uur`.
- **Toets:** `toets.mjs:909` (over middernacht en over de overgang naar wintertijd).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/timer'`, `timerVenster`, `timerActie` | `uren.mjs:884`, `app.js:1258`, `app.js:837` |
