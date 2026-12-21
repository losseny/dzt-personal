# Sjabloon: een module beschrijven

> **Status:** besloten (Losseny, 20 december 2026: de proef met Uren is goed; geen megabestanden, alles verdeeld over bestanden en mappen).

Een module is een **map** met een bestand per onderwerp en een bestand per functionaliteit. De map beschrijft **wat v1 doet**, op
één meetpunt. Het is geen ontwerp voor v2 en geen oordeel. Het is de basis voor het vervolgonderzoek tot op functie en bestand: elke
functionaliteit wijst daarom naar de bestanden en regels waar hij in de code staat.

**Voorbeeld:** [modules/uren-en-reizen/uren/](../modules/uren-en-reizen/uren/uren.md).

## De map

```
modules/<domein>/<module>/
  <module>.md                          het begin: wat het is, afbakening, wie mag wat, de lijst van functionaliteiten
  functionaliteiten/
    <code>-01-<korte-naam>.md          één bestand per functionaliteit
    <code>-02-<korte-naam>.md
  gegevens.md                          tabellen en eenheden
  regels-en-grenzen.md                 wat de module altijd afdwingt of nooit doet
  achtergrondtaken.md
  flags-en-instellingen.md
  koppelingen.md                       andere modules, extern, Claude (MCP)
  offline-en-toestellen.md             alleen als het geldt
  herkomst.md                          besluiten: wie, wanneer, bron
  toetsen.md
  verschillen-documentatie-en-code.md
  knelpunten.md
  open-vragen.md
```

- De naam van een bestand zegt waar het over gaat. Eén onderwerp per bestand.
- Een onderwerp dat voor de module niet geldt, krijgt geen bestand; `<module>.md` noemt in één regel waarom het ontbreekt.
- Wordt een bestand lang doordat er meer dan één onderwerp in zit, dan wordt het een map met een bestand per onderwerp
  (bijvoorbeeld `koppelingen/extern.md` en `koppelingen/andere-modules.md`).
- Heeft een module meer dan dertig functionaliteiten, groepeer ze dan in submappen van `functionaliteiten/` op onderdeel of scherm
  (bijvoorbeeld `functionaliteiten/weekroute/`) en noem de groepen in `<module>.md`.
- De code van een functionaliteit is een afkorting van drie letters van de module met een volgnummer (`URN-01`). De afkorting staat
  in [indeling.md](indeling.md).

## Regels bij het schrijven

1. **Alleen wat in de code staat.** Elke bewering heeft een vindplaats: `bestand:regel` in de repo van het portaal op het meetpunt.
   Wat je zelf in de code hebt gelezen, is `[gecontroleerd]`. Wat alleen in `CLAUDE.md` of `docs/` staat en niet in de code is
   teruggevonden, is `[alleen documentatie]`. Wat je niet kon vaststellen, is `[onbekend]`. Vul nooit iets in op gevoel.
2. **Geen schattingen.** Geen aantallen, tijden of percentages die niet letterlijk uit de code of een telling komen.
3. **Geen oplossingen.** Een knelpunt is een waarneming met een vindplaats. Schrijf er niet bij hoe v2 het moet doen.
4. **v1 is alfa.** Dat iets in v1 gebouwd of gerepareerd is, betekent niet dat het probleem is opgelost. Beschrijf wat de code doet.
5. **Herkomst.** Bij een besluit: wie, wanneer (absolute datum) en waar het staat (`CLAUDE.md` met de kop van de sectie, een plan
   in `docs/`, een commentaar in de code). Neem een citaat alleen over als het in de bron staat.
6. **Niet overnemen:** geheimen en hun waarden (alleen de naam van de plek), namen van klanten, persoonlijke gegevens van
   medewerkers en de inhoud van Strategie, HR, Fit, Groei, Financiën en Privé. Van die onderdelen beschrijf je alleen wat het
   scherm kan en wie erbij mag. Namen van medewerkers staan alleen in `herkomst.md`, als degene die iets besloot of zei.
7. **Namen die hard in de code staan** (een klant, een project, een collega, een e-mailadres): noem alleen de vindplaats met
   "namen niet overgenomen".
8. **Taal.** Nederlands, kort en feitelijk. Geen emoji's. Geen komma voor "en". Absolute datums. Namen uit de code (routes,
   tabellen, flags) blijven zoals ze in de code staan, in `code-opmaak`.
9. **Afbakening.** Wat bij een andere module hoort, noem je alleen in `koppelingen.md`, met de naam van die module. Toont een
   scherm van deze module een scherm van een andere module, dan staat dat ook daar.
10. **Routes en taken in gedeelde bestanden.** Een module heeft vaak routes buiten zijn eigen bestanden, vooral in `server.mjs`,
    en schermen in `app.js`. Zoek de routes, taken en schermen van de module ook daar
    ([inventaris/routes/](../inventaris/routes/routes.md), [inventaris/achtergrondtaken.md](../inventaris/achtergrondtaken.md)) en
    noem ze in `<module>.md`.
11. **Zekerheid per functionaliteit.** Elk bestand van een functionaliteit heeft één regel Zekerheid. Wijkt een losse bewering
    daarvan af, dan staat de markering bij die bewering.
12. **Meer schermen voor hetzelfde werk.** Verschillen de mogelijkheden per scherm, beschrijf de functionaliteit dan per scherm.

## `<module>.md`

```markdown
# Module: <naam>

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `<8 tekens>` (<datum>).
**Stand van dit document:** concept | nagekeken | vastgesteld door Losseny (<datum>).
**Geschreven door:** <wie>, <datum>.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Twee tot vijf zinnen: wat de module voor de gebruiker doet en waar hij in het portaal staat (menu, pad, host).

## Afbakening en bestanden

Wat hoort erbij en wat niet (met de module waar het wel hoort).

| Bestand | Rol | Aantal regels |
|---|---|---|

Bij een gedeeld bestand (`server.mjs`, `app.js`) staat "(deel)" achter het aantal.

Routes, taken en schermen van deze module in gedeelde bestanden: <bestand en regels>.

Gelezen, helemaal: <bestanden>. Gelezen, deels: <bestanden met regels>. Niet gelezen: <welke en waarom>.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|

## Functionaliteiten

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
```

## `functionaliteiten/<code>-<nr>-<korte-naam>.md`

```markdown
# <CODE>-01 <korte naam, vanuit de gebruiker>

**Module:** <link naar `../<module>.md`> · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `<8 tekens>` (<datum>).

- **Wat:** wat de gebruiker kan of wat het systeem doet, in gewone taal.
- **Stand in v1:** aan | achter de flag `<sleutel>` (beginwaarde uit de migratie) | schaduw (rekent mee, toont niets) |
  doorgestuurd (het scherm bestaat, de gebruiker wordt er vandaan gestuurd). Geen oordeel: alleen wat de code zegt, met vindplaats.
- **Wie:** rol of recht.
- **Schermen:** elk scherm en pad dat dit aanbiedt, of "geen scherm" (alleen API, alleen een taak).
- **Routes, functie of taak:** `METHODE /pad` (`bestand:regel`); zonder route de functie of de achtergrondtaak. Dient één route
  meerdere functionaliteiten, noem dan bij elke welk deel.
- **Regels:** de voorwaarden, grenzen en uitzonderingen die de code afdwingt, elk met een vindplaats.
- **Gegevens:** tabellen die het leest en schrijft.
- **Toets:** het toetsbestand dat dit dekt, of "geen toets gevonden".
- **Zekerheid:** `[gecontroleerd]`, `[alleen documentatie]` of `[onbekend]`, met wat er nog open is.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
```

## De andere bestanden

Elk bestand begint met `# <Module>: <onderwerp>` en de regel `**Module:** <link naar het hoofdbestand> · **Meetpunt:** …`.

| Bestand | Inhoud |
|---|---|
| `gegevens.md` | Tabel: tabel, wat erin staat, gemaakt in (migratie), gelezen of geschreven door. Daaronder de eenheden en vaste afspraken (centen, minuten, datums) |
| `regels-en-grenzen.md` | Wat de module nooit doet of altijd afdwingt, los van één functionaliteit: sloten, audit (met de audit-acties die de module schrijft), idempotentie, privacy |
| `achtergrondtaken.md` | Tabel: taak, soort, interval (code), wat hij doet, vindplaats. Soort is "regel" of "AI", uit de lijst `SOORT` in `achtergrond.mjs` |
| `flags-en-instellingen.md` | Tabel: sleutel, wat hij aan of uit zet, beginwaarde, vindplaats. Ook vaste grenzen uit de code (maxima, termijnen, tijdstippen) en wat de module op het toestel bewaart |
| `koppelingen.md` | Andere modules (wat deze van een andere gebruikt en andersom: imports, gedeelde tabellen, getoonde schermen); extern (wat erheen en terug gaat); Claude (de MCP-tools van deze module) |
| `offline-en-toestellen.md` | Wat er op het toestel staat, de wachtrij en wat er bij een botsing gebeurt |
| `herkomst.md` | Tabel: datum, wie, soort (besluit, gezegd, gevraagd, waarneming, regel), wat, bron. Staat er niet bij wie: `[onbekend]` |
| `toetsen.md` | Tabel: toetsbestand, in de keten, wat het dekt. Daaronder wat de toetsen niet dekken, voor zover te zien |
| `verschillen-documentatie-en-code.md` | Wat `CLAUDE.md`, `docs/` of een commentaar in de code of een migratie zegt en de code anders of niet doet, met beide vindplaatsen |
| `knelpunten.md` | Genummerde waarnemingen, zonder oplossing: wat je ziet, waar en waarom het een knelpunt kan zijn. Markeer onzekerheid |
| `open-vragen.md` | Wat alleen een mens kan beantwoorden (Dennie, Losseny), wat buiten de code ligt (de stand in productie) en wat niet is onderzocht |

## Wat de proef met Uren leerde (20 december 2026)

- De kernroutes van Uren staan in `server.mjs`, niet in de bestanden van de module: regel 10.
- Eén uur heeft twee schermen met verschillende mogelijkheden: regel 12 en het veld Schermen.
- Automaten en herkenning hebben geen route; één route dient soms meer functionaliteiten: het veld "Routes, functie of taak".
- Onderdelen achter een flag die uit begint, in de schaduw of op een scherm waar de gebruiker vandaan wordt gestuurd: het veld
  Stand in v1.
- In de code staan namen hard: regel 7.
- Het eerste document was één bestand van 904 regels. Losseny, 20 december 2026: *"mega bestanden zijn niet de bedoeling alles zo
  veel mogelijk verdeeld, zodat het makkelijk te zien welke bestand welk onderwerp bespreekt"*. Daarom een map per module.
