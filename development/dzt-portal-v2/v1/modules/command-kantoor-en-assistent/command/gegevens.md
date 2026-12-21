# Command: gegevens

**Module:** [Command](command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De bronbestanden van Command (`index.html`, `app.js` voor zijn eigen deel, `sw.js`; ook `jedag.js`, dat sinds 21 december 2026 bij vandaag-en-dag hoort) lezen of schrijven geen tabel in de
database. Alles gaat via routes van andere modules (zie [koppelingen](koppelingen.md)). Wat Command zelf bewaart, staat op het toestel.

## Op het toestel

| Plek | Sleutel of naam | Wat erin staat | Gemaakt en gebruikt in |
|---|---|---|---|
| IndexedDB | `dzt-uren-<id>`, store `cache` | Per pad het laatste `GET`-antwoord met de tijd (`{ j, op }`); ook `meta:notities_sinds` | `app.js:5105-5107`, `app.js:5138`, `app.js:6400` |
| IndexedDB | `dzt-uren-<id>`, store `notities` | Volledige kopie van de notities | `app.js:5106`, `app.js:6399` |
| IndexedDB | `dzt-uren-<id>`, store `wachtrij` | Wachtende wijzigingen: pad, methode, inhoud, sleutel, gemaakt, pogingen | `app.js:5107`, `app.js:5184`, `app.js:6385` |
| IndexedDB | `dzt-uren-<id>`, store `mislukt` | Wat de server weigerde, met fout en tijd | `app.js:5107`, `app.js:6387` |
| Cache Storage | `dzt-schil-18` | De pagina en haar scripts, het manifest, iconen en stijl | `sw.js:11-17`, `sw.js:61` |
| Cache Storage | `dzt-gedeeld` | Een gedeelde video voor DZT Content | `sw.js:34` |
| `localStorage` | `dzt-laatste-ik` | Id van de laatste gebruiker op dit toestel | `app.js:5113`, `app.js:5129` |
| `localStorage` | `dzt-klaargezet-<id>` | Tijd van het laatste klaarzetten | `app.js:5297` |
| `localStorage` | `dzt-thema` | Licht of donker als vaste keuze | `app.js:85`, `app.js:3166` |
| `localStorage` | `dzt-portaal` | `1`: Command doet alsof het op het portaal draait (lokaal proberen) | `app.js:111` |
| `localStorage` | `menu-groepen` | Open of dicht per kopje van het menu | `app.js:328-331` |
| `localStorage` | `dzt-home-<dag>` | Stand van het startscherm: weg, gezien, net, chat | `app.js:6957-6966` |
| `localStorage` | `mk-dicht` | Ingeklapte momentkaarten (hooguit twintig) | `app.js:7232`, `app.js:7272` |
| `localStorage` | `dzt-flits` | Flitsmeister bij vertrek aan of uit | `app.js:7031-7032` |
| `localStorage` | `dzt-rit-volgen` | Dat de gebruiker zijn rit wil laten volgen (geen positie) | `app.js:7044` |
| `localStorage` | `dzt-vertrek` | Reisblokken waarop Ik vertrek is getikt (hooguit tien) | `app.js:7085-7090` |
| `localStorage` | `dzt-auto` | In de auto sinds (vervalt na 3 uur) | `app.js:7092-7096` |
| `localStorage` | `dzt-mail-herstel:<id>:…`, `dzt-notitie:<id>:…` | Herstelkopieën van mail en notities (van andere modules); weg bij uitloggen | `app.js:314`, `app.js:4421-4422`, `app.js:6486` |

## Eenheden en vaste afspraken

- Uren in hele minuten, geld in hele centen (strings van de server) (`app.js:2`).
- De klok van het thema en het startscherm is die van Amsterdam (`app.js:89`, `jedag.js:184`).
- Een wachtend item heeft een negatief id (`app.js:5186`).
- Een positie (lengte- en breedtegraad) gaat alleen in een verzoek naar de server en wordt op het toestel niet bewaard (`app.js:7014-7020`,
  `app.js:7083`, `app.js:7126`).

## Tabellen

Geen. Welke tabellen de routes achter Command lezen, staat bij de module van die route.
