# MKT-24 Uitschrijven met woordtijden

**Module:** [Marketing en content](../../marketing-en-content.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server schrijft de gesproken tekst van de video uit, met een begin- en eindtijd per woord. Dat gebeurt via de Whisper-API van OpenAI, of op de machine zelf als het losse gereedschap video-editor er staat.
- **Stand in v1:** achter de flag `content` (true) voor het aanbieden; de ronde zelf kijkt niet naar de flag (`content/routes.mjs:196-243`). Zonder OpenAI-sleutel en zonder lokaal gereedschap wacht de video (`content/routes.mjs:218-219`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de achtergrondtaak `content` (MKT-33).
- **Schermen:** geen eigen scherm; de editor toont zolang dat de stand en ververst elke 5000 ms (`content/scherm.js:146-151`).
- **Routes, functie of taak:** `contentRonde` (`content/routes.mjs:215-229`); `peil` (`content/media.mjs:36-43`), `schrijfUit` (`content/media.mjs:49-62`), `schrijfUitLokaal` (`content/media.mjs:70-77`).
- **Regels:**
  - De ronde pakt de oudste video met status `wacht` of `uitschrijven` (`content/routes.mjs:206-207`) en zet hem op `uitschrijven` (`content/routes.mjs:220`).
  - Lokaal als `DZT_VIDEO_EDITOR` gezet is en `bewerk.py` en de Python van de `.venv` bestaan (`content/media.mjs:65-67`); dan gaat er niets naar OpenAI en is geen sleutel nodig (commentaar `content/routes.mjs:216`). Het model kiest `DZT_VIDEO_MODEL` (`content/media.mjs:72`); time-out drie uur (`content/media.mjs:74`).
  - Anders met de sleutel `openai` (`server.mjs:2312`; in de kluis met `uren-` ervoor, `geheimen.mjs:18`). Het geluid gaat eerst naar Opus, mono, 16 kHz, 24 kbit/s (`content/media.mjs:51`) en dan naar `https://api.openai.com/v1/audio/transcriptions` met `whisper-1`, taal `nl`, woordtijden en een prompt met stopwoorden en vaktermen (`content/media.mjs:46`, `content/media.mjs:52-57`; termen niet overgenomen); time-out 10 minuten (`content/media.mjs:57`).
  - `peil` eist beeld, geluid en een duur van minstens 1 seconde (`content/media.mjs:39-41`). Fouten worden codes in `fout_code`, zoals `content_geen_geluid`, `content_whisper_<status>` of `content_whisper_onbereikbaar` (`content/media.mjs:39-41`, `content/media.mjs:58-59`, `content/routes.mjs:210-214`); het scherm vertaalt ze naar tekst (`content/scherm.js:16-21`).
  - Gelukt: status `review`, met `seconden`, `woorden` en het knipvoorstel (MKT-25) (`content/routes.mjs:224-225`); het tijdelijke geluidsbestand gaat weg (`content/routes.mjs:226`).
  - ffmpeg en ffprobe draaien als eigen proces met lagere prioriteit en een time-out van standaard 60 minuten; stderr gaat niet in het log (`content/media.mjs:21-33`). Zonder ffmpeg doet de ronde niets aan video's (`content/routes.mjs:205`, `content/media.mjs:18`).
- **Gegevens:** schrijft `content_item` (`status`, `seconden`, `woorden`, `knippen`, `fout_code`); leest en schrijft bestanden in de map van de video.
- **Toets:** `content/toets.mjs:115` (met nep-Whisper, `content/toets.mjs:1-2`).
- **Zekerheid:** `[gecontroleerd]`; welk van de twee wegen in productie gebruikt wordt, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `contentRonde` (tak uitschrijven) | `content/routes.mjs:215` |
| `peil`, `schrijfUit`, `schrijfUitLokaal`, `lokaalAanwezig`, `draai`, `PROMPT` | `content/media.mjs:36`, `content/media.mjs:49`, `content/media.mjs:70`, `content/media.mjs:67`, `content/media.mjs:22`, `content/media.mjs:46` |
