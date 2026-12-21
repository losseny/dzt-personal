# KPO-13 Orders en leveringen: de trein

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de orders van de klant (nummer, onderwerp, PO, datum akkoord) en per zending een balk met zes haltes: Ordered, Confirmed, Shipped, In transit, Delivered, Installed, met vervoerder en trackingnummer.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** wie het portaal ziet.
- **Schermen:** `/mijn#orders` (`klantportaal/scherm.js:395-408`); tegel Deliveries underway op Overview (`klantportaal/scherm.js:254-255`, `klantportaal/scherm.js:265`).
- **Routes, functie of taak:** `GET /api/mijn`, deel orders en zendingen (`klantportaal/routes.mjs:273-284`); `zendingStap` (`klantportaal/routes.mjs:65-72`).
- **Regels:** een order is een offerte met PO-nummer of een versie op akkoord, niet afgewezen of vervallen (`klantportaal/routes.mjs:272-277`). De stap volgt uit de laatst gevulde datum; een verwachte datum zonder verzending telt niet (`klantportaal/routes.mjs:65-72`); Shipped zonder verwachte datum heet Shipped, met verwachte datum In transit (`klantportaal/scherm.js:121`). De klant ziet nooit de offerte-id of `row_version` (`klantportaal/routes.mjs:282-284`). De stand komt volgens het scherm uit orderbevestigingen en verzendberichten van leveranciers (`klantportaal/scherm.js:407`); de enige schrijvende weg in deze module is de hand van de eigenaar (KPO-14) `[gecontroleerd]`.
- **Gegevens:** leest `offerte`, `offerte_versie`, `zending`.
- **Toets:** `klantportaal/toets.mjs:329`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zendingStap` | `klantportaal/routes.mjs:65` |
| `orders`, `zendingStand`, `HALTES`, `balk` | `klantportaal/scherm.js:395`, `:121`, `:27`, `:114` |
