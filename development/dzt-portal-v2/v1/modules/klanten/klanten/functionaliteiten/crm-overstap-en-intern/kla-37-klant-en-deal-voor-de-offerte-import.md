# KLA-37 Klant en deal voor de offerte-import

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor de offerte-import en andere modules: bij welke klant hoort een mailadres, welke klant is zeker op een domein en welke ene open deal hoort bij een offerte.
- **Stand in v1:** aan, zonder flag; geen route (`klanten/routes.mjs:170-199`, `klanten/routes.mjs:237`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; in het proces van de server.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `importKoppeling` (`klanten/routes.mjs:174`), doorgegeven aan Sales (`server.mjs:923`), Werk (`server.mjs:1049`), Mail (`server.mjs:466`) en de offerte uit mail (`server.mjs:1690`).
- **Regels:** zonder gelezen klantgegevens `null` (`klanten/routes.mjs:176`); `klantVan`: heel adres of domein, ook dat van het Email-veld (`klanten/routes.mjs:180-181`); `klantZeker`: alleen een domein dat letterlijk in het veld Domeinen van die klant staat (`klanten/routes.mjs:182-187`); `deal`: draagt een deal het offertenummer als Document ID, dan alleen die en alleen als hij open en van deze klant is; anders precies één open deal op `Proposal` of `Negotiation` zonder Document ID; de waarde is `kans-<id>` (`klanten/routes.mjs:188-197`).
- **Gegevens:** de klantgegevens van KLA-10; `externe_ref`.
- **Toets:** geen directe toets gevonden; de afnemers toetsen met een nagebootste koppeling (`toets-offerte-uit-mail.mjs:227`, `werk/toets-a.mjs:167`).
- **Zekerheid:** `[gecontroleerd]` voor de functie; hoe de afnemers hem gebruiken is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `importKoppeling` | `klanten/routes.mjs:174` |
