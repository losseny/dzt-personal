# KTH-11 De lijst van open dossiers met de volgende stap

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een lijst van alle open offertedossiers met per dossier de klant, de streefdatum, de stand per leverancier, de eerstvolgende stap en of het vandaag aandacht vraagt. Andere schermen en het Kantoor lezen deze lijst.
- **Stand in v1:** aan; een functie zonder flag (`kantoor/dossier.mjs:182-204`). `[gecontroleerd]`.
- **Wie:** wat de aanroeper toelaat: in Opvolgen alleen met `offerte.lezen` (`opvolgen/routes.mjs:62`); in het dossier bij een offerte met `offerte.lezen` en `tarief.lezen` (KTH-01).
- **Schermen:** Sales › Opvolgen (`opvolgen/routes.mjs:62`, module sales); de context van Chief in het Kantoor (`kantoor/bronnen.mjs:332`, module kantoor-motor); de dagmelding van KTH-12; de kaart van KTH-01.
- **Routes, functie of taak:** `dossierLijst` (`kantoor/dossier.mjs:182`); `inkoopStand` (`kantoor/dossier.mjs:133-141`).
- **Regels:**
  - Open dossier: offerte in concept met een klantaanvraag, of ter review (`review_op`), of met minstens één inkoopvraag (`kantoor/dossier.mjs:186-187`). Volgorde: streefdatum, zonder datum achteraan (`kantoor/dossier.mjs:188`).
  - Kleur en tekst per inkoopvraag: prijs groen, antwoord blauw, concept grijs, te laat bellen rood, te laat opvolgen rood, anders oranje "wacht tot <datum>" (`kantoor/dossier.mjs:133-141`).
  - `rood` = streefdatum voorbij bij een concept (`kantoor/dossier.mjs:193`).
  - De volgende stap in deze volgorde: ter review met het aantal punten en rode punten; bellen; opvolgen; antwoord lezen; prijsaanvraag versturen; offerte vullen of maken; prijsaanvragen klaarzetten; wachten op (`kantoor/dossier.mjs:196-200`).
  - `vandaag` = ter review, rood, een rode of beantwoorde inkoopvraag, of een prijs zonder regels in de offerte (`kantoor/dossier.mjs:202`).
  - De naam van de leverancier komt uit `LEVERANCIERS`, anders het opgeslagen id (`kantoor/dossier.mjs:34`, `kantoor/dossier.mjs:192`).
- **Gegevens:** leest `offerte`, `klant`, `mail_threads`, `offerte_inkoop`.
- **Toets:** `kantoor/toets-dossier.mjs:135-139`; `toets-offerte-uit-mail.mjs:182-187` (dossier ter review).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `dossierLijst` | `kantoor/dossier.mjs:182` |
| `inkoopStand` | `kantoor/dossier.mjs:133` |
| Aanroepers | `opvolgen/routes.mjs:62`, `kantoor/bronnen.mjs:332`, `kantoor/motor.mjs:1157`, `kantoor/dossier.mjs:218` |
