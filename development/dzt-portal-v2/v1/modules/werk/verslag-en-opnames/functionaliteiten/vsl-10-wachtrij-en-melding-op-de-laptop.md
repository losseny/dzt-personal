# VSL-10 Wachtrij en melding op de laptop

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laptopapp bewaart elke uitgeschreven notitie versleuteld tot het portaal hem aannam, stuurt de wachtrij bij elke nieuwe notitie, bij het starten en op verzoek. Daarna vraagt hij de uitkomst op voor een melding.
- **Stand in v1:** aan, als deel van de laptopapp. `[gecontroleerd]`.
- **Wie:** de gebruiker van de laptop.
- **Schermen:** meldingen van Windows; menu-item Wachtrij versturen (`stemnotitie/laptop/dzt_stem.py:233`).
- **Routes, functie of taak:** `Wachtrij` (`stemnotitie/laptop/dzt_stem.py:92-104`), `verstuur_wachtrij` (`stemnotitie/laptop/dzt_stem.py:181-194`), `uitkomst` (`stemnotitie/laptop/dzt_stem.py:196-209`), `Verbinding.verzoek` (`stemnotitie/laptop/dzt_stem.py:75-89`); aan de kant van het portaal `POST /api/stemnotitie` (VSL-12) en `GET /api/stemnotitie/:uuid` (VSL-13).
- **Regels:**
  - Elke notitie is één bestand `<uuid>.bin` in `%APPDATA%\DZT Stem\wachtrij`, versleuteld met Windows DPAPI (`stemnotitie/laptop/dzt_stem.py:29-31`, `stemnotitie/laptop/dzt_stem.py:99-100`, `stemnotitie/laptop/dzt_stem.py:56-61`).
  - Elk verzoek draagt de kop `x-dzt-toestel` en, als ingesteld, de koppen van een Cloudflare Access-servicetoken; wachttijd 15 s (`stemnotitie/laptop/dzt_stem.py:80-86`).
  - Antwoord 200 of 202: het bestand weg en de uitkomst opvragen in een eigen draad (`stemnotitie/laptop/dzt_stem.py:189-191`). 403: melding "Deze laptop is ingetrokken" en de notitie blijft staan (`stemnotitie/laptop/dzt_stem.py:187-188`). Een andere 4xx dan 429: het bestand weg en "Niet aangenomen (<code>)" (`stemnotitie/laptop/dzt_stem.py:192-194`). Geen verbinding: melding en de rest wacht (`stemnotitie/laptop/dzt_stem.py:185-186`).
  - Drie seconden na het starten stuurt de app de wachtrij (`stemnotitie/laptop/dzt_stem.py:249`).
  - De uitkomst: hooguit 15 keer, elke 2 s; bij een status anders dan `ontvangen` een melding per status: gekoppeld bij een klant, een voorstel ("Misschien … ? Koppel hem in Command."), zonder klant, tegengehouden of niet verwerkt; anders "de verwerking loopt nog" (`stemnotitie/laptop/dzt_stem.py:196-209`).
- **Gegevens:** op de laptop de map `wachtrij`; in het portaal `stem_notitie` (via de routes).
- **Toets:** `stemnotitie/laptop/test_dzt_stem.py:56` (offline: versleuteld in de wachtrij, later met dezelfde uuid), `stemnotitie/laptop/test_dzt_stem.py:66` (ingetrokken: melding en bewaard), `stemnotitie/laptop/test_dzt_stem.py:104` (DPAPI).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `Wachtrij`, `versleutel`, `ontsleutel`, `_dpapi` | `stemnotitie/laptop/dzt_stem.py:92`, `stemnotitie/laptop/dzt_stem.py:56`, `stemnotitie/laptop/dzt_stem.py:60`, `stemnotitie/laptop/dzt_stem.py:42` |
| `verstuur_wachtrij`, `uitkomst` | `stemnotitie/laptop/dzt_stem.py:181`, `stemnotitie/laptop/dzt_stem.py:196` |
