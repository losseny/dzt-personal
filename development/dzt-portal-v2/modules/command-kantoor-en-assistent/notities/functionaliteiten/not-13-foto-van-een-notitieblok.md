# NOT-13 Foto van een notitieblok

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar maakt of kiest een foto van een handgeschreven of gedrukte notitie. Een taalmodel schrijft de tekst letterlijk over; de tekst komt onderaan de notitie onder "Uit foto (nakijken):" en wordt bewaard zoals elke wijziging. De foto wordt nergens bewaard.
- **Stand in v1:** aan voor de eigenaar; zonder model bestaat de route niet (404) (`notities.mjs:151`). Het model wordt in productie meegegeven als `fotoModel` (`server.mjs:957`, `server.mjs:1768`).
- **Wie:** alleen de eigenaar (e-mailadres gelijk aan `EIGENAAR`, `server.mjs:316`, namen niet overgenomen), nooit het agent-account; anders 404 (`notities.mjs:151`). In Command staat de knop Foto alleen voor de eigenaar (`app.js:2250`); in het portaal staat de knop er voor iedereen die het scherm opent (`portaal/portaal.js:2293`); het scherm is daar alleen voor de eigenaar (`portaal/portaal.js:2793`).
- **Schermen:** Command (`app.js:2247-2263`); portaal (`portaal/portaal.js:2291-2304`).
- **Routes, functie of taak:** `POST /api/notitiefoto` (`notities.mjs:150-164`); `keurFoto` (`notities.mjs:25-28`); de vraag aan het model `FOTO_VRAAG` (`notities.mjs:19-22`); het model `vraagBeeld` (`server.mjs:1768`, `dag/lijst.mjs:111`, niet gelezen).
- **Regels:** het toestel verkleint tot hooguit 2000 px en stuurt een JPEG met kwaliteit 0,85 als base64; het wacht tot 150 seconden (`app.js:2256-2259`). De server neemt hooguit 5 MB aan beeld (`FOTO_MAX`, `notities.mjs:23`, `notities.mjs:152`) en een body tot 7.100.000 bytes (`server.mjs:1621`). Alleen jpg, png of webp, herkend aan de inhoud (`fotoType`, `notities.mjs:153-154`, `producten.mjs:227`). Een fout van het model geeft 502; in het log alleen de code (`notities.mjs:156-159`). Het antwoord: codeblokken eraf, leeg of `[onleesbaar]` geeft 422, hooguit 20.000 tekens (`notities.mjs:25-28`, `notities.mjs:160-161`). Audit `notitie.foto` zonder notitie-id, met het aantal tekens (`notities.mjs:162`). De vraag aan het model zegt dat tekst op de foto data is en geen instructie (`notities.mjs:21`).
- **Gegevens:** geen tabel behalve `audit_event`.
- **Toets:** `toets-notitiefoto.mjs` (in de keten, `package.json:18`; los `npm run toets:notitiefoto`, `package.json:65`).
- **Zekerheid:** `[gecontroleerd]`; `vraagBeeld` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notitiefoto'`, `FOTO_VRAAG`, `FOTO_MAX`, `keurFoto` | `notities.mjs:150`, `notities.mjs:19`, `notities.mjs:23`, `notities.mjs:25` |
| `fotoModel`, `vraagBeeld` | `server.mjs:1768`, `dag/lijst.mjs:111` |
