# SVC-22 Nieuwe klus uit een taaktemplate

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de klantpagina in Command kiest de eigenaar een taaktemplate uit de kennisbank ("Template: …"), een collega en een notitie; er komt één ticket met de stappen als afvinklijst en links naar de handleidingen.
- **Stand in v1:** aan. Met `werk.schrijver` aan een ticket in Service; uit een issue in Linear-team Service (`klus/templates.mjs:96-112`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`), anders 404 (`klus/templates.mjs:70`).
- **Schermen:** Command, klantpagina, blok Nieuwe klus (`app.js:8972-8990`). Niet op de Werk-schil (`server.mjs:250`).
- **Routes, functie of taak:** `GET /api/klus` (`klus/templates.mjs:72-76`), `POST /api/klus` (`klus/templates.mjs:77-113`).
- **Regels:** alleen templates met afvinkstappen (`klus/templates.mjs:74`, `klus/templates.mjs:89`). Een stap is een regel met een streepje, een leeg vakje (teken U+2610) en de tekst; "(zie: titel)" wordt een link naar dat kennisrecord (`klus/templates.mjs:24-27`). Wie: alleen een naam uit de vaste lijst van collega's in `kantoor/linear.mjs` (`klus/templates.mjs:82`, namen niet overgenomen); die moet een actief account hebben (`klus/templates.mjs:97-98`). Notitie hooguit 400 tekens (`klus/templates.mjs:85`). De omschrijving hooguit 1900 tekens: eerst vallen de links weg, dan wordt afgekapt op een hele regel (`klus/templates.mjs:21`, `klus/templates.mjs:30-39`). Hooguit één klus per template per klant per dag via de markering als `bron_ref` (`klus/templates.mjs:95`, `klus/templates.mjs:99-100`). Audit `klus.ticket` (`klus/templates.mjs:101`, `klus/templates.mjs:111`). Zonder Linear-sleutel en zonder `werk.schrijver` 409 (`klus/templates.mjs:80`).
- **Gegevens:** leest `kennis_item`, `klant`, `gebruiker`; schrijft `werkitem` via `maakTicket`.
- **Toets:** `klus/toets.mjs` (stappen en tekst, zonder database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakKlusRoutes`, `stappenUit`, `klusTekst` | `klus/templates.mjs:69`, `klus/templates.mjs:24`, `klus/templates.mjs:30` |
| `projectTemplateTekst`, `fasesUitTemplate` (voor Projecten) | `klus/templates.mjs:48`, `klus/templates.mjs:53` |
| blok Nieuwe klus | `app.js:8972` |
