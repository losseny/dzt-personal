# URN-23 Een voorstel wegvegen

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de medewerker zegt nee op een voorstel; het komt daarna niet meer terug.
- **Stand in v1:** aan; geen flag in de code van de route (`uren.mjs:988-992`). De knop in Command hoort bij het scherm `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.eigen`.
- **Schermen:** Command (`app.js:1178-1181`, `app.js:1116`); Uren-app (`urenapp/urenapp.js:396-399`, `urenapp/urenapp.js:1138`).
- **Routes, functie of taak:** `POST /api/urenvoorstel` met `nee` en `datum` (`uren.mjs:988-992`).
- **Regels:** de sleutel begint met `agenda:`, `mail:`, `linear:`, `dagplan:` of `reis:` (`uren.mjs:988`). Het antwoord `nee` gaat in `uur_assistent`; een bestaand antwoord wordt overschreven (`uren.mjs:989-990`). Audit `uurvoorstel.nee` (`uren.mjs:991`). De Uren-app veegt na Opslaan van een aangepast voorstel het voorstel zelf weg met dezelfde route (`urenapp/urenapp.js:1138`).
- **Gegevens:** schrijft `uur_assistent`.
- **Toets:** `toets.mjs:1198`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenvoorstel'` (tak `nee`) | `uren.mjs:988` |
