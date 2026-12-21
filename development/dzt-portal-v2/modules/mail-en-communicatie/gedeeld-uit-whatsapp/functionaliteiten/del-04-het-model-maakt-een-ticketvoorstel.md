# DEL-04 Het model maakt een ticketvoorstel (de ronde `deel`)

**Module:** [Gedeeld uit WhatsApp](../gedeeld-uit-whatsapp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak pakt het oudste wachtende bericht, geeft het model de tekst en de lijst van actieve klanten en bewaart het gekeurde voorstel: of het zakelijk is, een titel, een klant uit de lijst of geen, een omschrijving, een prioriteit en waarom.
- **Stand in v1:** aan; geen flag in de code (`server.mjs:2305-2311`). Soort `ai` (`achtergrond.mjs:40`). `[gecontroleerd]`.
- **Wie:** het systeem.
- **Schermen:** geen scherm; de uitkomst staat in DEL-06.
- **Routes, functie of taak:** taak `deel` met `elke('deel', 2 * 60e3, ...)` (`server.mjs:2307-2311`); `deelRonde` (`deel/routes.mjs:59-75`); `deelPrompt` (`deel/kern.mjs:32-46`); `keurVoorstel` (`deel/kern.mjs:51-63`); `jsonUit` (`kantoor/werkwoord.mjs:242-246`).
- **Regels:**
  - De ronde zet het oudste bericht met status `wacht` op `bezig` met `bezig_op = now()`, met `FOR UPDATE SKIP LOCKED`; zonder bericht geeft hij `leeg` (`deel/routes.mjs:60-62`).
  - De prompt krijgt de tekst als data tussen drie aanhalingstekens; drie of meer `"` in de tekst worden `''`, zodat de tekst het blok niet kan sluiten (`deel/kern.mjs:38-43`, `deel/toets.mjs:23`). De klanten staan erin als `id | naam`, alleen `klant.actief`, op naam gesorteerd (`deel/routes.mjs:64`, `deel/kern.mjs:45-46`). De prompt noemt een persoon en het bedrijf (`deel/kern.mjs:32`; namen niet overgenomen).
  - De prompt vraagt alleen JSON met `zaak`, `titel`, `klant_id`, `omschrijving`, `prioriteit` (0 tot 4) en `waarom` (`deel/kern.mjs:33-37`).
  - Het model wordt aangeroepen met `vraagClaudeStroom` en een `timeoutMs` van `3 * 60e3` (`server.mjs:2308`).
  - De keuring: de eerste `{` tot de laatste `}` als JSON (`kantoor/werkwoord.mjs:242-246`); geen object of een lege titel geeft `null` (`deel/kern.mjs:52-55`). De titel hooguit 200 tekens met witruimte samengevoegd, de omschrijving hooguit 2000, waarom hooguit 300 (`deel/kern.mjs:48`, `deel/kern.mjs:54`, `deel/kern.mjs:59`, `deel/kern.mjs:61`). `zaak` is alleen `false` als het model letterlijk `false` gaf (`deel/kern.mjs:57`). Een `klant_id` die geen geheel getal is of niet in de lijst staat, wordt `null` (`deel/kern.mjs:58`, `deel/toets.mjs:29`). Een prioriteit buiten 0 tot 4 wordt 0 (`deel/kern.mjs:60`).
  - Geen voorstel: fout met code `deel_json` (`deel/routes.mjs:66`). Bij een fout gaat het bericht op `fout` met de code van de fout (hooguit 60 tekens, anders `deel_fout`) (`deel/routes.mjs:70-73`).
  - Het resultaat wordt alleen geschreven als het bericht nog op `bezig` staat; legt de eigenaar het weg terwijl het model bezig is, dan blijft het weg (`deel/routes.mjs:67-68`, `deel/routes.mjs:72`, `deel/toets.mjs:139-143`).
  - Gaf de ronde iets anders dan `leeg`, dan wekt hij zichzelf meteen opnieuw, tot de rij leeg is (`server.mjs:2309`). Gewekt wordt hij ook door DEL-01 en DEL-02 (`deel/routes.mjs:50`, `deel/routes.mjs:104`). De vaste tik van `2 * 60e3` is het vangnet (`server.mjs:2307`).
- **Gegevens:** leest `klant`; schrijft `deelbericht` (`status`, `bezig_op`, `voorstel`, `fout_code`).
- **Toets:** `deel/toets.mjs:23-30` (prompt en keuring), `deel/toets.mjs:119-151` (de ronde met een nepmodel).
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeStroom` zelf (welk model, welke kosten) is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `deelRonde` | `deel/routes.mjs:59` |
| `deelPrompt` | `deel/kern.mjs:32` |
| `keurVoorstel` | `deel/kern.mjs:51` |
| `elke('deel', ...)` | `server.mjs:2307` |
| `vraagClaudeStroom` | `kantoor/motor.mjs` (import op `server.mjs:193`) |
