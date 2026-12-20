# URN-35 De reisvraag achteraf op de dag

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een klantuur zonder reis staat één regel Reis naar …? met knoppen; één tik schrijft heen en terug met de voorgestelde reistijd of legt vast dat er geen reis of geen reisuur was.
- **Stand in v1:** achter de flag `uren.reisrij`, beginwaarde false (`migraties/1185-reisrij.sql:27`); voor anderen dan de eigenaar ook achter `uren.reisrij.team`, beginwaarde false (`migraties/1185-reisrij.sql:28`). De controle staat op `urenapp/routes.mjs:50` en `urenapp/routes.mjs:376`; het scherm toont de vraag alleen met de reisrij aan (`urenapp/urenapp.js:468`). `[gecontroleerd]`; de stand van de flags in productie is `[onbekend]`.
- **Wie:** `uur.eigen` en `rit.eigen`, niet het agent-account, reisrij aan (`urenapp/routes.mjs:372`, `urenapp/routes.mjs:376`).
- **Schermen:** Uren-app, bij Te bevestigen en in het venster van de dag (`reisVraagRij`, `urenapp/urenapp.js:469-490`).
- **Routes, functie of taak:** `POST /api/urenreis` (`urenapp/routes.mjs:371-410`).
- **Regels:** alleen `retour` of `geen` (`urenapp/routes.mjs:374-375`). Het uur is van de gebruiker, geen correctie, niet vergrendeld, geen reisuur en de week is open (`urenapp/routes.mjs:377-380`); er hangt nog geen reisuur aan (`urenapp/routes.mjs:381`). De plek is die van de rit of komt uit het verzoek en is geen kantoor of thuis (`urenapp/routes.mjs:383-384`). Met een reistijd geeft de server 409 als er die dag al een reis naar die plek staat of al een los reisuur (`urenapp/routes.mjs:389-393`). Geen bij een rit met km wordt de soort `retour` zonder reisuur (`urenapp/routes.mjs:396`). Heeft het uur nog geen rit, dan komt die erbij; de km alleen als er die dag nog geen km naar die plek staan (`urenapp/routes.mjs:400-407`). Welke uren de vraag krijgen bepaalt `UrenLogica.reisOpen` (`urenapp/logica.js:291-304`).
- **Gegevens:** schrijft `rit`, `uur`.
- **Toets:** `urenapp/toets.mjs:398-583`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/urenreis'`, `UrenLogica.reisOpen`, `reisVraagRij` | `urenapp/routes.mjs:371`, `urenapp/logica.js:291`, `urenapp/urenapp.js:469` |
