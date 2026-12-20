# Sjabloon: moduledocument

Een moduledocument beschrijft **wat v1 doet**, per functionaliteit, op één meetpunt. Het is geen ontwerp voor v2 en geen oordeel.
Het is de basis voor het vervolgonderzoek tot op functie en bestand: elke functionaliteit wijst daarom naar de bestanden en regels
waar hij in de code staat.

## Regels bij het schrijven

1. **Alleen wat in de code staat.** Elke bewering heeft een vindplaats: `bestand:regel` in `~/Projects/dzt-portal` op het meetpunt.
   Wat je zelf in de code hebt gelezen, is `[gecontroleerd]`. Wat alleen in `CLAUDE.md` of `docs/` staat en niet in de code is
   teruggevonden, is `[alleen documentatie]`. Wat je niet kon vaststellen, is `[onbekend]`. Vul nooit iets in op gevoel.
2. **Geen schattingen.** Geen aantallen, tijden of percentages die niet letterlijk uit de code of een telling komen.
3. **Geen oplossingen.** Een knelpunt is een waarneming met een vindplaats. Schrijf er niet bij hoe v2 het moet doen.
4. **v1 is alfa.** Dat iets in v1 gebouwd of gerepareerd is, betekent niet dat het probleem is opgelost. Beschrijf wat de code doet.
5. **Herkomst.** Bij een besluit: wie, wanneer (absolute datum) en waar het staat (`CLAUDE.md` met de kop van de sectie, een plan
   in `docs/`, een commentaar in de code). Neem een citaat alleen over als het in de bron staat.
6. **Niet overnemen:** geheimen en hun waarden (alleen de naam van de plek), namen van klanten, persoonlijke gegevens van
   medewerkers en de inhoud van Strategie, HR, Fit, Groei, Financiën en Privé. Van die onderdelen beschrijf je alleen wat het
   scherm kan en wie erbij mag.
7. **Taal.** Nederlands, kort en feitelijk. Geen emoji's. Geen komma voor "en". Namen uit de code (routes, tabellen, flags) blijven
   zoals ze in de code staan, in `code-opmaak`.
8. **Afbakening.** Wat bij een andere module hoort, noem je alleen onder Koppelingen, met de naam van die module. Toont een scherm
   van deze module een scherm van een andere module, dan staat dat ook onder Koppelingen.
9. **Routes in gedeelde bestanden.** Een module heeft vaak routes buiten zijn eigen bestanden, vooral in `server.mjs`. Zoek de
   routes en taken van de module ook daar ([inventaris/02-routes.md](inventaris/02-routes.md),
   [inventaris/04-achtergrondtaken.md](inventaris/04-achtergrondtaken.md)) en noem ze in sectie 2.
10. **Zekerheid per blok.** Elke functionaliteit heeft één regel Zekerheid. Wijkt een losse bewering daarvan af, dan staat de
    markering bij die bewering. Zet deze leeswijzer bovenaan het document.
11. **Namen die hard in de code staan** (een klant, een project, een collega, een e-mailadres): noem alleen de vindplaats met
    "namen niet overgenomen".
12. **Omvang.** Heeft een module meer dan één scherm of app voor hetzelfde werk, beschrijf dan de functionaliteit per scherm als
    de mogelijkheden verschillen. Wordt het document daardoor te groot om in één keer te lezen, meld dat; splitsen is een besluit
    bij de indeling ([indeling.md](indeling.md)).

## Wat de proef met Uren leerde (20 december 2026)

De punten 9 tot en met 12 hierboven en de velden Stand in v1, Schermen en "Routes, functie of taak" hieronder komen uit de
proefmodule [modules/uren.md](modules/uren.md). Dat document is geschreven met de eerste versie van dit sjabloon: het heeft nog
"Waar" in plaats van "Schermen" en geen veld Stand in v1.

## Opbouw

```markdown
# Module: <naam>

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `<8 tekens>` (<datum>).
**Stand van dit document:** concept | nagekeken | vastgesteld door Losseny (<datum>).
**Geschreven door:** <wie>, <datum>.

## 1. Wat het is

Twee tot vijf zinnen: wat de module voor de gebruiker doet en waar hij in het portaal staat (menu, pad, host).

## 2. Afbakening en bestanden

Wat hoort erbij en wat niet (met de module waar het wel hoort).

| Bestand | Rol | Aantal regels |
|---|---|---|

Bij een gedeeld bestand (`server.mjs`, `app.js`) staat "(deel)" achter het aantal.

Routes en taken van deze module in gedeelde bestanden: <bestand en regels>.

Gelezen: <welke bestanden helemaal, welke deels>. Niet gelezen: <welke en waarom>.

## 3. Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|

## 4. Functionaliteiten

Een genummerde lijst, één blok per functionaliteit. De code is een korte afkorting van de module met een volgnummer (`URN-01`).

### <CODE>-01 <korte naam, vanuit de gebruiker>

- **Wat:** wat de gebruiker kan of wat het systeem doet, in gewone taal.
- **Stand in v1:** aan | achter de flag `<sleutel>` (beginwaarde uit de migratie) | schaduw (rekent mee, toont niets) |
  doorgestuurd (het scherm bestaat, de gebruiker wordt er vandaan gestuurd). Geen oordeel: alleen wat de code zegt.
- **Wie:** rol of recht.
- **Schermen:** elk scherm en pad dat dit aanbiedt, of "geen scherm" (alleen API, alleen een taak).
- **Routes, functie of taak:** `METHODE /pad` (`bestand:regel`); zonder route de functie of de achtergrondtaak. Dient één route
  meerdere functionaliteiten, noem dan bij elke welk deel.
- **Regels:** de voorwaarden, grenzen en uitzonderingen die de code afdwingt, elk met een vindplaats.
- **Gegevens:** tabellen die het leest en schrijft.
- **Toets:** het toetsbestand dat dit dekt, of "geen toets gevonden".
- **Zekerheid:** `[gecontroleerd]`, `[alleen documentatie]` of `[onbekend]`, met wat er nog open is.

## 5. Gegevens

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|

Eenheden en vaste afspraken (centen, minuten, datums) die in deze module gelden.

## 6. Regels en harde grenzen

Wat de module nooit doet of altijd afdwingt, los van één functionaliteit (sloten, audit, idempotentie, privacy). Ook de
audit-acties die de module schrijft.

## 7. Achtergrondtaken

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|

Soort is "regel" of "AI", uit de lijst `SOORT` in `achtergrond.mjs` (zie `inventaris/04-achtergrondtaken.md`).

## 8. Flags en instellingen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|

Ook hier: vaste grenzen uit de code (maxima, termijnen, tijdstippen) en wat de module op het toestel bewaart (`localStorage`,
IndexedDB), elk met een vindplaats.

## 9. Koppelingen

- **Andere modules:** wat deze module van een andere gebruikt en wat een andere van deze gebruikt (imports, gedeelde tabellen).
- **Extern:** diensten buiten het portaal, met wat erheen en terug gaat.
- **Claude (MCP):** de tools die bij deze module horen.

## 10. Offline en toestellen

Alleen als het geldt: wat er op het toestel staat, de wachtrij en wat er bij een botsing gebeurt. Deze sectie is leidend; het
blok in sectie 4 verwijst hierheen.

## 11. Herkomst

| Datum | Wie | Soort (besluit, gezegd, gevraagd, waarneming, regel) | Wat | Bron |
|---|---|---|---|---|

Staat er niet bij wie het zei of besloot: `[onbekend]`.

## 12. Toetsen

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|

Wat de toetsen niet dekken, voor zover te zien.

## 13. Verschillen tussen documentatie en code

Wat `CLAUDE.md`, `docs/` of een commentaar in de code of een migratie zegt en de code anders of niet doet, met beide vindplaatsen.

## 14. Knelpunten

Waarnemingen, zonder oplossing. Per punt: wat je ziet, waar en waarom het een knelpunt kan zijn. Markeer onzekerheid.

## 15. Open vragen en niet onderzocht

Wat alleen een mens kan beantwoorden (Dennie, Losseny) en wat buiten de code ligt (de stand in productie, de inhoud van de database).

## 16. Ingangen voor het vervolgonderzoek

Per functionaliteit de functies en bestanden waar het diepere onderzoek moet beginnen.

| Functionaliteit | Functie of onderdeel | Bestand en regel |
|---|---|---|
```
