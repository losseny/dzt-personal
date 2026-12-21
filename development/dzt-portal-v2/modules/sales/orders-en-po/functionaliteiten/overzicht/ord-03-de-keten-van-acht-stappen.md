# ORD-03 De keten van acht stappen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per order de stappen Aanvraag, Offerte, Akkoord, PO, Inkopen, Leveren, Factureren en Nazorg, elk met een stand (`klaar`, `bezig`, `open`, `overgeslagen`, `nvt`); daarbij de huidige stap.
- **Stand in v1:** aan (`orders/orders.mjs:337`). `[gecontroleerd]`.
- **Wie:** zoals ORD-01.
- **Schermen:** acht bolletjes in de kolom Stap met de naam van de huidige stap (`orders/scherm.js:132-133`); de keten met datums en uitleg bovenaan de details (`orders/scherm.js:86-90`, `orders/scherm.js:107`).
- **Routes, functie of taak:** `KETEN` (`orders/orders.mjs:140-141`), `orderKeten` (`orders/orders.mjs:148-170`), `ketenNu` (`orders/orders.mjs:172`), in `GET /api/orders` (`orders/orders.mjs:337`).
- **Regels:**
  - Aanvraag: klaar met de datum van het eerste bericht van het aanvraaggesprek, anders (bij een gekoppelde deal) de datum van de offerte; zonder aanvraag `nvt` (`orders/orders.mjs:196-198`, `orders/orders.mjs:153`).
  - Offerte: klaar als de lopende versie is uitgegeven of de status `verstuurd` of `akkoord` is, anders bezig (`orders/orders.mjs:154`, `orders/orders.mjs:199`).
  - Akkoord en PO: klaar of open (`orders/orders.mjs:155-156`).
  - Inkopen en Leveren: `nvt` zonder project; anders uit de tellingen van de inkoopregels, met een tekst als "2/3 besteld" (`orders/orders.mjs:157-158`).
  - Factureren: open zonder facturen, klaar als alles is uitgegeven of betaald, anders bezig; draagt `betaald` (`geen`, `deel`, `alles`) (`orders/orders.mjs:151`, `orders/orders.mjs:159-160`, `orders/orders.mjs:167`).
  - Nazorg: `nvt` zonder project, klaar met de datum waarop het project is afgerond, bezig als alles gefactureerd is; draagt `care` als de klant een lopend Care-contract heeft (`orders/orders.mjs:161`, `orders/orders.mjs:168`, `orders/orders.mjs:200-201`).
  - Een open stap vóór de laatste klare stap wordt `overgeslagen`, maar alleen bij PO en bij Inkopen en Leveren als er geen enkele inkoopregel is; Akkoord blijft open (`orders/orders.mjs:163-165`).
  - De huidige stap is de eerste die niet klaar, `nvt` of overgeslagen is (`orders/orders.mjs:172`).
- **Gegevens:** dezelfde gegevens als ORD-01; leest ook `care_contract` en `mail_messages` (voor de aanvraagdatum).
- **Toets:** `orders/toets.mjs:118-179` (puur), `orders/toets.mjs:859-871` (uit de database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KETEN`, `orderKeten`, `ketenNu` | `orders/orders.mjs:140`, `orders/orders.mjs:148`, `orders/orders.mjs:172` |
| De ketenweergave in het scherm | `orders/scherm.js:86`, `orders/scherm.js:132` |
