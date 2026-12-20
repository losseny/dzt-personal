# URN-25 De assistent schrijft zekere uren voor de eigenaar

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk uur schrijft het systeem de zekere agendavoorstellen van gisteren en eerder deze week in de open week van de eigenaar, met bron `assistent`. Met de vlag uit draait dezelfde ronde en wordt hij teruggedraaid.
- **Stand in v1:** schaduw: achter de flag `uren.automatisch`, beginwaarde false (`migraties/029-uren-assistent.sql:20-21`). Met de flag uit draait de ronde, eindigt de transactie met `ROLLBACK` en is de stand `schaduw` (`uren.mjs:693`, `uren.mjs:700`, `uren.mjs:724`). De taak wordt niet aangemaakt als de omgevingsvariabele `UREN_PG` gezet is (`server.mjs:2262`, `server.mjs:2393`). `[gecontroleerd]`; de stand van de flag in productie is `[onbekend]`.
- **Wie:** alleen het account van de eigenaar, met `uur.eigen` (`uren.mjs:694-698`).
- **Schermen:** geen scherm; de regels zijn in Command herkenbaar aan de tag assistent en de knop Ongedaan (`app.js:708`, `app.js:913`, `app.js:1091-1093`).
- **Routes, functie of taak:** geen route; de taak `uren-automaat` (`server.mjs:2393-2398`); functie `urenAutomaat` (`uren.mjs:691-727`).
- **Regels:** de taak draait niet voor 06:00 Nederlandse tijd (`server.mjs:2394`). De periode loopt van de maandag van deze week tot en met gisteren (`uren.mjs:699`). Alleen voorstellen met een tijd die zeker zijn en een project hebben (`uren.mjs:709`); overgeslagen bij overlap op de dag, bij een dag die de andere automaat al deed, of bij een zelf geboekt uur op hetzelfde project die dag (`uren.mjs:705-707`, `uren.mjs:712`). Elk voorstel hooguit één keer via `uur_assistent` met antwoord `auto` (`uren.mjs:715-716`). Een geweigerde keuring telt als overgeslagen (`uren.mjs:722`). Met de vlag `uren.automatisch` uit eindigt de transactie met `ROLLBACK` en geeft de ronde de stand `schaduw` met de tellingen (`uren.mjs:693`, `uren.mjs:700`, `uren.mjs:724`). Audit `uur.aangemaakt` met bron `assistent` (`uren.mjs:720`).
- **Gegevens:** schrijft `uur`, `uur_assistent`; leest `gebruiker`, `rol_permissie`, `gebruiker_uit`, `agenda_auto_run`.
- **Toets:** `toets.mjs:1219`, `toets.mjs:1223`.
- **Zekerheid:** `[gecontroleerd]`; de stand van de vlag in productie is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `urenAutomaat`, de taak `uren-automaat` | `uren.mjs:691`, `server.mjs:2393` |
