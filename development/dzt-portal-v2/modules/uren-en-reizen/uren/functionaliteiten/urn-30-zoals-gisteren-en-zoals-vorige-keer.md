# URN-30 Zoals gisteren en Zoals vorige keer

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stukken van de laatste dag met uren lezen en met één tik naar een lege dag kopiëren, of als startpunt in het formulier gebruiken.
- **Stand in v1:** aan; geen flag in de code van de routes (`urenapp/routes.mjs:176-191`). Eén regel hangt aan de flag `uren.reisrij`, beginwaarde false: met de reisrij aan is een gekoppeld reisuur geen eigen stuk (`migraties/1185-reisrij.sql:27`, `urenapp/routes.mjs:105`). De chips in Command horen bij het scherm `#uren`, dat is doorgestuurd (zie URN-45). `[gecontroleerd]`.
- **Wie:** de eigen gegevens; het schrijven vraagt wat URN-28 vraagt.
- **Schermen:** Uren-app: knop op een lege dag (`urenapp/urenapp.js:401-412`) en chips in het stukvenster (`urenapp/urenapp.js:797`, `urenapp/urenapp.js:1143-1144`); Command leest alleen de lijst voor chips (`app.js:1038-1048`).
- **Routes, functie of taak:** `GET /api/urenkopie?voor=` (`urenapp/routes.mjs:176`), `POST /api/urenkopie` (`urenapp/routes.mjs:177-191`); functie `laatsteDag` (`urenapp/routes.mjs:97-109`).
- **Regels:** de laatste dag ligt hooguit 31 dagen voor de gevraagde datum (`urenapp/routes.mjs:98`). Kopiëren zet eerst de week vast en weigert als er op de doeldag al iets staat (409, `urenapp/routes.mjs:179-180`); de brondag moet de laatste dag met uren zijn (`urenapp/routes.mjs:181-182`). Een reis heen en terug gaat mee met zijn reisuur, geen reis blijft geen reis, een dag met alleen heen, hotel of terug komt over zonder km en zonder soort (`urenapp/routes.mjs:185-189`). Met de reisrij aan is een gekoppeld reisuur geen eigen stuk (`urenapp/routes.mjs:105-108`).
- **Gegevens:** leest `uur`, `rit`; schrijft via URN-28.
- **Toets:** `urenapp/toets.mjs:165`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `laatsteDag`, `'POST /api/urenkopie'`, `kopieKnop` | `urenapp/routes.mjs:97`, `urenapp/routes.mjs:177`, `urenapp/urenapp.js:401` |
