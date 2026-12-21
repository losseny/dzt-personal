# SVC-28 Maak kennisartikel uit Troubleshoot

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** van een beantwoorde vraag eerst een concept voor een kennisartikel (zonder klantnaam, IP of bedrag); op Opslaan komt het in de kennisbank via de gewone weg.
- **Stand in v1:** als SVC-27. `[gecontroleerd]`.
- **Wie:** als SVC-27.
- **Schermen:** de knop Maak kennisartikel onder een antwoord en het blad (`werk/scherm.js:1340`, `werk/scherm.js:1351-1362`).
- **Routes, functie of taak:** `POST /api/werk/:id/troubleshootartikel` (`werk/troubleshoot.mjs:266-284`); opslaan roept `POST /api/learningkennisschrijf` aan (module Learning, `werk/troubleshoot.mjs:281`).
- **Regels:** alleen een vraag met stand klaar van dit ticket (`werk/troubleshoot.mjs:270-271`). Zonder opslaan: het concept, met de codes van het privacyfilter als algemene woorden, IP's en bedragen eruit (`werk/troubleshoot.mjs:126-132`, `werk/troubleshoot.mjs:272-275`). Met opslaan: titel, symptoom en inhoud verplicht; een IP-adres of bedrag geeft 400 (`werk/troubleshoot.mjs:276-279`). De regel "Bron: uit ticket <sleutel>" komt eronder (`werk/troubleshoot.mjs:280-281`). Soort Troubleshooting. Audit `werkitem.troubleshootartikel` (`werk/troubleshoot.mjs:282`).
- **Gegevens:** leest `werk_troubleshoot`; schrijft via Learning in `kennis_item` `[onbekend]` (niet gelezen).
- **Toets:** `werk/toets-troubleshoot.mjs` (Maak kennisartikel).
- **Zekerheid:** `[gecontroleerd]` voor deze route.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werk/:id/troubleshootartikel'`, `artikelConcept` | `werk/troubleshoot.mjs:266`, `werk/troubleshoot.mjs:127` |
| `artikelBlad` | `werk/scherm.js:1351` |
