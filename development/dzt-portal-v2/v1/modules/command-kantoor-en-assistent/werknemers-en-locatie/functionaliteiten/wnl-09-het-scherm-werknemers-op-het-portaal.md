# WNL-09 Het scherm Werknemers op het portaal

**Module:** [Werknemers en locatie](../werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een bord dat elke Claude-sessie toont als een collega met een kaart: wie aan het werk is, wie op de gebruiker wacht en wat vandaag klaar is, met de taaklijst als balk. Het scherm ververst zichzelf.
- **Stand in v1:** aan.
- **Wie:** het scherm opent alleen met `ik.command` (`portaal/portaal.js:2801`); de gegevens komen alleen voor de eigenaar ([WNL-05](wnl-05-het-bord-lezen.md)). Een ander met `ik.command` krijgt bij de eerste lezing de 404 als fout (`portaal/portaal.js:1833`).
- **Schermen:** `/#werknemers` op het portaal (`portaal/portaal.js:2801`). Ingangen: het menu Werknemers onder Team (`dzt-schil.js:686-687`, icoon `dzt-schil.js:857`) en de kaart AI-werknemers in Instellingen (`portaal/portaal.js:1938`). De functie staat in `portaal/portaal.js`, een bestand van de module home.
- **Routes, functie of taak:** `werknemersScherm` (`portaal/portaal.js:1764-1852`); leest `GET /api/werknemers` (`portaal/portaal.js:1833`).
- **Regels:**
  - Bovenaan drie tellers: aan het werk, wacht op jou en klaar vandaag, met "Live · elke 5 seconden" (`portaal/portaal.js:1839-1840`).
  - "Wie doet wat": een rij gezichten van de sessies die wachten of bezig zijn, met titel, wat hij nu doet, stand en tijd; een tik scrolt naar de kaart (`portaal/portaal.js:1820-1823`, `portaal/portaal.js:1841`).
  - Drie kolommen: Wacht op jou, Aan het werk, Klaar vandaag, elk met een tekst als hij leeg is (`portaal/portaal.js:1842-1845`). Klaar vandaag is `klaar` of `gestopt` met `laatst` op de dag van vandaag in Amsterdam (`portaal/portaal.js:1768`, `portaal/portaal.js:1834-1836`).
  - De kaart (`portaal/portaal.js:1798-1818`): initialen uit de titel (`portaal/portaal.js:1769`); een vaste kleur per sessie uit het sessie-id, uit tien kleuren (`portaal/portaal.js:1771-1772`); het werkgebied afgeleid uit de mapnaam (`portaal/portaal.js:1774-1780`); de werkplek of de computer en de branch (`portaal/portaal.js:1803`); onder "Doet nu", "Vraagt jou" of "Resultaat" de vraag, de lopende stap of de samenvatting (`portaal/portaal.js:1784-1788`, `portaal/portaal.js:1805-1806`); een balk met een stuk per stap en het aantal af (`portaal/portaal.js:1791-1792`, `portaal/portaal.js:1807`); de tijd sinds de start, de wachttijd of het tijdstip (`portaal/portaal.js:1789`); de signalen ([WNL-07](wnl-07-signalen-stil-en-te-groot.md)); "Alle stappen" om uit te klappen (`portaal/portaal.js:1811`); de samenvatting als de sessie nog loopt (`portaal/portaal.js:1812`); de volgende stap ([WNL-06](wnl-06-altijd-een-volgende-stap.md)); onderaan de starttijd en Open sessie ([WNL-10](wnl-10-een-antwoord-kopieren-en-de-sessie-openen.md)).
  - Daaronder de achtergrondcollega's ([WNL-08](wnl-08-achtergrondcollegas-van-vandaag.md)).
  - Verversen: elke 5 seconden opnieuw lezen en tekenen (`portaal/portaal.js:1850`); een verborgen tabblad vraagt niets op (`portaal/portaal.js:1831`); na een fout wacht het 5, 10, 20 tot hooguit 60 seconden (`portaal/portaal.js:1833`); een fout bij de eerste lezing gaat naar boven (`portaal/portaal.js:1833`). Een uitgeklapte lijst blijft open na verversen (`portaal/portaal.js:1837`, `portaal/portaal.js:1849`). Het stopt als de gebruiker het scherm verlaat (`portaal/portaal.js:1828`, `portaal/portaal.js:2801`).
  - Het scherm schrijft niets: een regel, geen AI; het vat niets samen (`portaal/portaal.js:1760-1761`).
- **Gegevens:** geen eigen; via `GET /api/werknemers`.
- **Toets:** geen toets gevonden voor het scherm.
- **Zekerheid:** `[gecontroleerd]`. De stijl van het scherm (klassen `wn-…`) is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `werknemersScherm` | `portaal/portaal.js:1764` |
| `kaart`, `team`, `kolom` | `portaal/portaal.js:1798`, `portaal/portaal.js:1820`, `portaal/portaal.js:1825` |
| De lus van verversen | `portaal/portaal.js:1827-1851` |
| Menu en route | `dzt-schil.js:687`, `portaal/portaal.js:2801` |
