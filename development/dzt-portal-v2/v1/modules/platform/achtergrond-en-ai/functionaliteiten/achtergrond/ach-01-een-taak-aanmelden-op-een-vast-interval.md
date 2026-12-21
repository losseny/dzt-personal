# ACH-01 Een taak aanmelden op een vast interval

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server meldt elke terugkerende taak aan met een naam, een interval in milliseconden en een functie (de ronde). Het register start die ronde daarna zelf op het interval.
- **Stand in v1:** aan (`server.mjs:1742-1743`).
- **Wie:** geen gebruiker; alleen de code van de server en het Kantoor roept `elke` aan.
- **Schermen:** geen scherm. De aangemelde taken zijn te zien in ACH-13.
- **Routes, functie of taak:** geen route; functie `elke(naam, ms, fn, { soort })` (`achtergrond.mjs:191-201`), gemaakt door `maakAchtergrond` (`achtergrond.mjs:136`). Aanroepen: `server.mjs` (een telling met zoeken geeft 85 regels met `elke('`) en `kantoor/motor.mjs:1207`.
- **Regels:**
  - Aanmelden zet het interval `elk` op de taak, zet `bezig` leeg, zet de soort als die bekend is, markeert de taak als actief en onthoudt de ronde voor het wekken (`achtergrond.mjs:192-194`).
  - De eerste tik komt na een willekeurige verschuiving van 0 tot het kleinste van het interval en 60 seconden, plus het interval zelf (`achtergrond.mjs:200`).
  - Een taak met een interval langer dan een uur krijgt na `eerste` (standaard `60e3`) een eerste ronde als de laatste poging ouder is dan het interval of er nooit was (`achtergrond.mjs:196`, `achtergrond.mjs:136`).
  - Alle timers zijn `unref`: ze houden het proces niet in leven (`achtergrond.mjs:196`, `achtergrond.mjs:200`).
  - Wat `elke` teruggeeft is het handvat van de verschuiving; `clearInterval` daarop stopt de taak alleen voor de eerste tik (commentaar `achtergrond.mjs:199`).
- **Gegevens:** geen tabel bij het aanmelden; de stand per taak staat in het geheugen en komt via ACH-06 in `instelling`.
- **Toets:** `achtergrond.mjs:284`, `achtergrond.mjs:431-436` (lang interval), `toets.mjs:310-318`.
- **Zekerheid:** `[gecontroleerd]`. De 85 aanroepen in `server.mjs` zijn niet een voor een gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakAchtergrond`, `elke` | `achtergrond.mjs:136`, `achtergrond.mjs:191` |
| Het register in de server | `server.mjs:1742-1743` |
| De lus van het Kantoor via `elke` | `kantoor/motor.mjs:1207` |
