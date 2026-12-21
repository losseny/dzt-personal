# VND-60 De Je dag-kaart: samenvatting, Let op en Misschien vergeten

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kaart met de samenvatting van de dag, een regel over wat niet gelezen is, Let op (met tijd of afzender) en Misschien vergeten. Misschien vergeten toont alleen wat niet op Wat nu staat: drie in beeld en de rest onder "en N meer". De kaart tekent wat de server als `kaart.jedag` meegeeft; de inhoud maakt `jeDag` in `vandaag/dag.mjs` ([VND-25](../je-dag-en-moment/vnd-25-je-dag-uit-code-let-op-en-vergeten.md)), aangeroepen in de opener van het Kantoor (`kantoor/routes.mjs:84`). Deze functionaliteit is het tekenen in de browser (`jedag.js:1-76`).
- **Stand in v1:** niet in beeld. `blok` wordt alleen aangeroepen door `ochtend()` in het gesprek (`app.js:10119-10120`, `app.js:6833`); het gesprek vraagt de opener alleen nog vanaf het oude Vandaag (`app.js:6839`) en het startscherm zet het gesprek zonder opener neer (`app.js:7342`). `wat` wordt alleen aangeroepen door het oude Vandaag (`app.js:7923`), dat niet meer getoond wordt (`app.js:366-367`, [VND-28](../je-dag-en-moment/vnd-28-het-oude-scherm-vandaag.md)). `[gecontroleerd]`
- **Wie:** de eigenaar (de opener van het Kantoor) `[onbekend]` voor andere rollen; `jedag.js` zelf keurt niemand.
- **Schermen:** geen in beeld. Het script `jedag.js` laadt op de pagina van Command vóór `app.js` (`index.html:1877`) en zet zijn functies in `globalThis.jeDag` (`jedag.js:854`); het is een gewoon script zonder export (`jedag.js:7-9`).
- **Routes, functie of taak:** `sleutelsVan`, `filter`, `blok`, `wat` (`jedag.js:12-76`); geen eigen route. De pagina haalt het bestand op als `GET /jedag.js` (`server.mjs:1196`).
- **Regels:**
  - De sleutels van Wat nu: het Gmail-gesprek (`g:`), het gesprek in DZT Mail (`m:`), de todo (`todo:`) en de keten (`keten:`) (`jedag.js:12-17`).
  - Misschien vergeten laat weg wat op Wat nu staat; zonder sleutels (Wat nu niet gelezen) geeft `filter` niets (`jedag.js:18-20`).
  - Zolang Wat nu laadt blijft het blok weg; is Wat nu niet helemaal gelezen, dan staat er "Wat nu is nog niet helemaal gelezen; wat hier zou staan, is onbekend." (`jedag.js:3-5`, `jedag.js:22-24`, `jedag.js:42`, `jedag.js:51`).
  - Drie rijen in beeld, de rest onder "en N meer"; een open "en N meer" blijft open (`jedag.js:41`, `jedag.js:49`, `jedag.js:52-53`). Geen lege kop (`jedag.js:48`).
  - Niet opnieuw tekenen wat niet veranderd is (`jedag.js:43-47`).
  - Wat niet gelezen is, staat als één regel onder de samenvatting: "Niet gelezen: … Wat daar staat, is onbekend." (`jedag.js:66-67`).
  - Let op toont de tijd (met "morgen") of het hoofd van de afzender; een rode streep staat er alleen bij `ernst: 'voor'` (`jedag.js:68-71`).
  - Een link met `https:` opent in een nieuw tabblad (Google Agenda); een link met `#` opent in de app; anders geen link (`jedag.js:27-28`).
  - Vraag Chief staat alleen bij een rij met een vraag en als `GEEN_CHAT` uit staat (`jedag.js:37`). `GEEN_CHAT` staat aan (`app.js:84`), dus de knop wordt niet getekend. Op regel 37 staat het commentaar midden in de aanroep van `h('button', …)`: de eigenschappen van de knop (`class`, `disabled`, `aria-label`, `onclick`) staan daardoor achter `//` en zijn geen code (`jedag.js:37-38`). `vraag` (één keer vragen tot herladen, `jedag.js:25-34`) wordt daardoor nergens aangeroepen.
  - Leest alleen; wat iets wijzigt, is een voorstel met Ja en Nee in het gesprek (`jedag.js:6`).
- **Gegevens:** geen.
- **Toets:** `vandaag/toets.mjs:497-560` (Misschien vergeten); in de keten via `package.json:18`.
- **Zekerheid:** `[gecontroleerd]`; `jedag.js` is op 21 december 2026 helemaal gelezen. Of de kaart nog ergens in beeld komt, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sleutelsVan`, `filter` | `jedag.js:12-20` |
| `vraag`, `rij`, `tekenVergeten`, `blok`, `wat` | `jedag.js:29-76` |
| Aanroepen | `app.js:7923`, `app.js:10120` |
| De inhoud op de server | `vandaag/dag.mjs:97`, `kantoor/routes.mjs:84` |
