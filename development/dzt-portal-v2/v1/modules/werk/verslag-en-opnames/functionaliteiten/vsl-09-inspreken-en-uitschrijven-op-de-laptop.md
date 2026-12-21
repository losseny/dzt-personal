# VSL-09 Inspreken en uitschrijven op de laptop

**Module:** [Verslag en opnames](../verslag-en-opnames.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de laptopapp DZT Stem neemt op zolang de eigen sneltoets ingedrukt is. Bij loslaten wordt de opname uitgeschreven, standaard via de Whisper-API van OpenAI of lokaal met faster-whisper. Alleen de tekst gaat naar het portaal. De audio staat alleen in het geheugen (`stemnotitie/laptop/dzt_stem.py:1-9`).
- **Stand in v1:** aan, als losse app op een Windows-laptop. Of hij op een laptop draait, is niet bewezen (`stemnotitie/fase0-bewijs.md:19-20`) `[onbekend]`.
- **Wie:** de gebruiker van de laptop met een sleutel uit VSL-20.
- **Schermen:** een icoon in het systeemvak met de menu-items Wachtrij versturen en Stoppen (`stemnotitie/laptop/dzt_stem.py:232-233`); meldingen van Windows.
- **Routes, functie of taak:** `Stem.start_opname`, `stop_opname`, `schrijf_uit`, `verwerk` (`stemnotitie/laptop/dzt_stem.py:141-179`); `whisper_api` (`stemnotitie/laptop/dzt_stem.py:117-128`); de sneltoets in `main` (`stemnotitie/laptop/dzt_stem.py:237-248`).
- **Regels:**
  - Standaard: sneltoets `ctrl+alt+n`, `spraak` `api`, `api_model` `whisper-1`, lokaal model `small`, taal `nl` (`stemnotitie/laptop/dzt_stem.py:32`).
  - Opnemen in mono op 16 kHz in het geheugen (`stemnotitie/laptop/dzt_stem.py:34`, `stemnotitie/laptop/dzt_stem.py:141-153`). De sneltoets wordt onderschept (`suppress=True`); loslaten van de laatste toets stopt de opname (`stemnotitie/laptop/dzt_stem.py:246-248`).
  - De Whisper-API krijgt de opname als WAV in een multipart-verzoek met de eigen OpenAI-sleutel, wachttijd 60 s; terug komt alleen tekst (`stemnotitie/laptop/dzt_stem.py:107-128`).
  - Lokaal: faster-whisper op de CPU met `int8` en een filter op stilte (`stemnotitie/laptop/dzt_stem.py:160-164`).
  - Geen verbinding met Whisper: melding "niet uitgeschreven" en de opname is weg (`stemnotitie/laptop/dzt_stem.py:169-174`). Minder dan drie tekens: "Niets verstaan." en geen verzoek (`stemnotitie/laptop/dzt_stem.py:175-176`).
  - Een notitie krijgt een nieuwe uuid, de tekst en het tijdstip in UTC; ze gaat eerst in de wachtrij en dan meteen naar het portaal (`stemnotitie/laptop/dzt_stem.py:177-179`; zie VSL-10).
- **Gegevens:** geen tabel; op de laptop de wachtrij (VSL-10).
- **Toets:** `stemnotitie/laptop/test_dzt_stem.py:34-77` (geen verzoek zonder sneltoets, één POST met alleen uuid, tekst en tijd, niets verstaan, de Whisper-API). Niet in `toets:keten` (`package.json:18`).
- **Zekerheid:** `[gecontroleerd]` voor de code; `[onbekend]` voor het gedrag op een echte laptop.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `Stem`, `verwerk`, `schrijf_uit` | `stemnotitie/laptop/dzt_stem.py:132`, `stemnotitie/laptop/dzt_stem.py:166`, `stemnotitie/laptop/dzt_stem.py:155` |
| `whisper_api`, `wav_bytes` | `stemnotitie/laptop/dzt_stem.py:117`, `stemnotitie/laptop/dzt_stem.py:107` |
| `main` (sneltoets en systeemvak) | `stemnotitie/laptop/dzt_stem.py:225` |
