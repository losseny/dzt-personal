# URN-16 Uren importeren uit CSV of Excel

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bestand met uren inlezen in twee stappen: eerst een voorbeeld dat niets schrijft, daarna de import van de geldige nieuwe regels.
- **Stand in v1:** aan voor de routes; geen flag in `urenimport.mjs` (`urenimport.mjs:195-216`). Het enige scherm, de knop Importeer, hoort bij Command `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.eigen` of `uur.alle.schrijven` (`urenimport.mjs:192`); voor een ander is `uur.alle.schrijven` nodig (`urenimport.mjs:168`). De knop is verborgen voor de rol stagiair (`app.js:722`).
- **Schermen:** Command, knop Importeer op `#uren` (`importVenster`, `app.js:614-643`); er is een sjabloon als CSV (`app.js:613`, `app.js:632`).
- **Routes, functie of taak:** `POST /api/urenvoorbeeld` (`urenimport.mjs:195-199`), `POST /api/urenimport` (`urenimport.mjs:201-216`).
- **Regels:** het bestand komt als base64 en is hooguit 3.000.000 bytes (`urenimport.mjs:20`, `urenimport.mjs:122`); een zip is Excel, de rest CSV in UTF-8 (`urenimport.mjs:123-128`); het oude `.xls` wordt geweigerd (`urenimport.mjs:127`). Hooguit 2000 regels (`urenimport.mjs:19`, `urenimport.mjs:142`). De kopregel is de eerste rij met een datumkolom; Project, Taak en Uren of Minuten zijn verplicht (`urenimport.mjs:136-140`); kolomnamen in het Nederlands of Engels (`urenimport.mjs:91-96`). Project, taak en medewerker worden op exacte naam gezocht zonder verschil in hoofdletters en spaties (`urenimport.mjs:97`, `urenimport.mjs:156-165`); een dubbele projectnaam vraagt de klant (`urenimport.mjs:157-158`). Elke regel gaat door `uurInvoer` (`urenimport.mjs:168`). Een regel die al precies zo bestaat krijgt status `bestaat` en wordt overgeslagen (`urenimport.mjs:169-171`). De 24 uur per dag telt ook de eerdere regels in hetzelfde bestand (`urenimport.mjs:172-178`). Bij de import wordt een regel die intussen niet meer past overgeslagen en gemeld (`urenimport.mjs:207-208`). Het voorbeeld krijgt geen bon in `command_receipt` (`server.mjs:1116`). Het verzoek mag hooguit 4.200.000 bytes zijn (`server.mjs:1621`). Audit per regel `uur.aangemaakt` met bron `import` en één keer `uren.geimporteerd` (`urenimport.mjs:211`, `urenimport.mjs:214`). De xlsx-lezer leest het eerste werkblad en zet een cel met tijdopmaak om naar `u:mm` (`urenimport.mjs:53-88`).
- **Gegevens:** schrijft `uur`; leest `project`, `klant`, `taak`, `project_taak`, `gebruiker`.
- **Toets:** `toets.mjs:2002`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakUrenImportRoutes`, `keurRegels`, `leesBestand`, `leesXlsx`, `leesZip`, `leesDatum`, `leesUren`, `importVenster` | `urenimport.mjs:191`, `urenimport.mjs:135`, `urenimport.mjs:119`, `urenimport.mjs:53`, `urenimport.mjs:24`, `urenimport.mjs:100`, `urenimport.mjs:110`, `app.js:614` |
