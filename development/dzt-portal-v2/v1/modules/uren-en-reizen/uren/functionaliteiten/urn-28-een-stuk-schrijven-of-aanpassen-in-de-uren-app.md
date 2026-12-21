# URN-28 Een stuk schrijven of aanpassen in de Uren-app

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één stuk van de dag in één keer: waar (kantoor, klant, thuis, beurs of reis), project en taak, duur of van–tot, wat gedaan, taak of ticket en bij een plek de rit met bestemming, vervoer en km. Aanpassen vervangt het oude stuk.
- **Stand in v1:** aan; geen flag in de code van de route (`urenapp/routes.mjs:112-160`). Alleen het deel `reis` in het verzoek staat achter de flag `uren.reisrij`, beginwaarde false (`migraties/1185-reisrij.sql:27`, `urenapp/routes.mjs:50`, `urenapp/routes.mjs:58`; zie URN-34). `[gecontroleerd]`.
- **Wie:** `uur.eigen` voor het uur (altijd het eigen uur, `urenapp/routes.mjs:81`); de rit alleen met `rit.eigen` (`urenapp/routes.mjs:85`).
- **Schermen:** Uren-app, `stukVenster` (`urenapp/urenapp.js:761-1175`).
- **Routes, functie of taak:** `POST /api/urenstuk` (`urenapp/routes.mjs:112-160`); binnen dezelfde transactie roept de route `POST /api/uren`, `POST /api/ritten` en bij vervangen `DELETE /api/uren/:id` aan (`urenapp/routes.mjs:44`, `urenapp/routes.mjs:82-86`).
- **Regels:** `waar` is leeg, `kantoor`, `klant` of `thuis` (`urenapp/routes.mjs:75`); thuis heeft geen km (`urenapp/routes.mjs:76`); `beurs` kan alleen bij een klant en zet `rit.doel` (`urenapp/routes.mjs:80`, `urenapp/routes.mjs:87`); het scherm stuurt Reis en Beurs als `waar: 'klant'` (`urenapp/urenapp.js:1124`, `urenapp/urenapp.js:1128`). De rit krijgt `agenda_id = 'uur:<id>'`, bestemming `Thuis`, `Kantoor` of de ingevulde plek en bij thuis vervoer `geen` (`urenapp/routes.mjs:84-86`). Met `voorstel` in het verzoek wordt eerst de week vastgezet en komt er geen uur als de titel al in een notitie op die dag staat of het voorstel al is beantwoord (409, `urenapp/routes.mjs:119-127`). Met `vervang` (id en `row_version`) moet het oude uur van de gebruiker zelf zijn (`urenapp/routes.mjs:138-139`); het oude uur wordt gewist en een nieuw geschreven (`urenapp/routes.mjs:148-150`); de kwalificatie blijft als project en taak gelijk blijven (`urenapp/routes.mjs:140`); zonder `koppel` in het verzoek gaat de oude koppeling aan ticket of taak mee, de taak alleen bij hetzelfde project (`urenapp/routes.mjs:132-135`, `urenapp/routes.mjs:157-158`); zonder `reis` blijven het reisuur en de soort reis bij het stuk (`urenapp/routes.mjs:151-154`); zonder `beurs` blijft het doel van de rit (`urenapp/routes.mjs:156`). De duur leest het scherm met `UrenLogica.duur` (`urenapp/logica.js:11-25`); van–tot zet de tijden vooraan in de notitie (`urenapp/urenapp.js:1126`, `urenapp/logica.js:193-196`). De km komen als voorstel uit een eerdere rit of uit de routeberekening (`urenapp/logica.js:135-140`, `urenapp/urenapp.js:1022-1052`).
- **Gegevens:** schrijft `uur`, `rit`, `werk_uur`, `projectstap_uur`; leest `uur_assistent`.
- **Toets:** `urenapp/toets.mjs:108`, `urenapp/toets.mjs:170`, `urenapp/toets.mjs:584` (beurs), `urenapp/toets.mjs:312-327` (km).
- **Zekerheid:** `[gecontroleerd]`; de keuring van `POST /api/ritten` staat in `ritten.mjs` en is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenstuk'`, `schrijf`, `stukVenster`, `UrenLogica.duur`, `kmActie` | `urenapp/routes.mjs:112`, `urenapp/routes.mjs:74`, `urenapp/urenapp.js:761`, `urenapp/logica.js:11`, `urenapp/logica.js:135` |
