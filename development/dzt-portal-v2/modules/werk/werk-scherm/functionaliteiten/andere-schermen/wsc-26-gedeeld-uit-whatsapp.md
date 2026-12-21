# WSC-26 Gedeeld uit WhatsApp

**Module:** [Werk-scherm](../../werk-scherm.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Inhoudelijk hoort dit scherm bij de module gedeeld-uit-whatsapp (`deel/`, commentaar `werk/scherm.js:923`). Hier staat alleen wat het scherm in de schil doet.

- **Wat:** wat de eigenaar deelde met de opdracht Naar DZT (of via Android, WSC-10), met het voorstel van het model voor een ticket. Een ticket komt er alleen op Maak ticket; Opnieuw vraagt een nieuw voorstel, Weg legt het weg. Bovenaan Mijn werk staat een kaartje als er iets open is.
- **Stand in v1:** aan; alleen de eigenaar, voor de rest geeft de route 404 (`werk/scherm.js:924`). `[gecontroleerd]` voor het scherm.
- **Wie:** de eigenaar; de router laat `#gedeeld` alleen toe met `werk.gebruiken` (`werk/scherm.js:4995`).
- **Schermen:** `#gedeeld` (`gedeeld`, `werk/scherm.js:937-996`); het kaartje `gedeeldRegel` op Mijn werk (`werk/scherm.js:929-933`).
- **Routes, functie of taak:** `GET /api/gedeeld` (`werk/scherm.js:931`, `werk/scherm.js:939`); `POST /api/gedeeld/:id/ticket` (`werk/scherm.js:983`); `POST /api/gedeeld/:id/opnieuw` (`werk/scherm.js:964`); `POST /api/gedeeld/:id/weg` (`werk/scherm.js:957`); daarnaast `GET /api/lijsten` en `GET /api/werk?filter=mijn` (`werk/scherm.js:939`).
- **Regels:**
  - Zolang een voorstel wacht of bezig is, vraagt het scherm elke 4000 ms de stand; op de achtergrond niet; het tekent pas opnieuw als een status veranderde en niet midden in het typen (`werk/scherm.js:940-952`).
  - Wat de eigenaar al aanpaste, blijft staan bij opnieuw tekenen (`gedeeldConcept`, `werk/scherm.js:925`).
  - Na Maak ticket een melding met de sleutel en Open, 8000 ms (`werk/scherm.js:934-936`).
- **Gegevens:** de tabellen achter `/api/gedeeld` horen bij de module gedeeld-uit-whatsapp.
- **Toets:** geen toets gevonden in de bronnen van deze module.
- **Zekerheid:** `[gecontroleerd]` voor 923-964 en 983; de rest van het scherm alleen op de aanroepen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `gedeeldRegel`, `gedeeld`, `ticketToast` | `werk/scherm.js:929`, `werk/scherm.js:937`, `werk/scherm.js:934` |
