# LRN-30 De AI-controle van een losse opdracht

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na inleveren vergelijkt het model elk antwoord met de antwoordrichting en geeft per vraag klopt, deels of mist met één zin. Dat is alleen advies voor de beoordelaar. Lukt het niet, dan start de beoordelaar hem opnieuw.
- **Stand in v1:** aan, behalve bij een opdracht met `controle: false` (`learning/extra.mjs:69`, `learning/extra.mjs:226`) `[gecontroleerd]`.
- **Wie:** het systeem start hem bij inleveren; opnieuw starten: een beoordelaar, niet bij zijn eigen werk en niet de agent (`learning/routes.mjs:585-595`). Alleen de beoordelaars zien de uitkomst (`learning/routes.mjs:237-242`, `migraties/999-learning-extra-controle.sql:1-2`).
- **Schermen:** `#keur/<opdracht>/<gebruiker>`, de regel AI-advies en de knop Opnieuw controleren (`learning.js:803-806`).
- **Routes, functie of taak:** `POST /api/learning` met `extracontrole` (`learning/routes.mjs:585-595`); `extraControle`, `controleStart`, `controleVerder` (`learning/routes.mjs:115-130`); `controlePrompt`, `leesControle` (`learning/extra.mjs:229-257`).
- **Regels:**
  - Naar het model gaan alleen vraag, richting en antwoord; nooit naam of e-mail; een antwoord dat op een wachtwoord lijkt, gaat niet mee (`learning/extra.mjs:221-224`, `learning/extra.mjs:229-232`).
  - De controle schrijft als de deelnemer zelf en alleen zolang hij ingeleverd is met precies dezelfde antwoorden (`learning/routes.mjs:105-108`, `learning/routes.mjs:129-130`).
  - De uitkomst staat in `controle`: `{"bezig": true}`, `{"ok": true, "per": [...]}` of `{"ok": false, "code": ...}` (`migraties/999-learning-extra-controle.sql:3`). Het log bevat alleen sleutel en code (`learning/routes.mjs:113`).
- **Gegevens:** schrijft `learning.extra.controle`.
- **Toets:** `learning/toets.mjs:559`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'extracontrole'`, `extraControle`, `controleStart` | `learning/routes.mjs:585`, `learning/routes.mjs:129`, `learning/routes.mjs:126` |
| `controlePrompt`, `leesControle`, `metControle`, `OORDELEN` | `learning/extra.mjs:229`, `learning/extra.mjs:246`, `learning/extra.mjs:226`, `learning/extra.mjs:225` |
