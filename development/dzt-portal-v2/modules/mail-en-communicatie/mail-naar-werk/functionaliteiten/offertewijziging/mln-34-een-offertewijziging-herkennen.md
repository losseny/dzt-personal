# MLN-34 Een offertewijziging herkennen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met vaste regels herkent het systeem dat een klant in een lopend salesgesprek vraagt de offerte aan te passen, of een technische vraag stelt over een typenummer. Dan plant het een mailactie `offertewijziging`.
- **Stand in v1:** achter het beleid `offertewijziging`, beginwaarde `schaduw` (`migraties/606-offertewijziging.sql:11`). Met `uit` wordt de actie `geen` met reden `uit` (`mail/offertewijziging.mjs:60-62`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de actieronde.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `herkenWijziging` (`mail/offertewijziging.mjs:40-51`), `keurWijziging` (`mail/offertewijziging.mjs:57-63`); aangeroepen in `mail/acties.mjs:304-305`; ook in `scripts/droogloop-offertewijziging.mjs:26-28`.
- **Regels:**
  - Alleen een salesgesprek; het nieuwste bericht is inkomend, van het domein van de klant (het eerste inkomende domein dat niet het eigen is), niet van een leverancier (`mail/offertewijziging.mjs:40-47`).
  - De nieuwe tekst van dat bericht vraagt om aanpassing van een offerte (vast woordpatroon in het Nederlands en Engels) of bevat een zin met een vraagteken en een typenummer (`mail/offertewijziging.mjs:31-34`, `mail/offertewijziging.mjs:48-49`).
  - Twijfel is nee (`mail/offertewijziging.mjs:12`).
  - De actie heeft id `mailactie:offertewijziging:<bericht-id>`: één per binnenkomend klantbericht (`mail/offertewijziging.mjs:19`, `mail/offertewijziging.mjs:58`). Titel `Offertewijziging: ` met het onderwerp, hooguit 200 tekens (`mail/offertewijziging.mjs:58-59`).
  - Geen actie (`geen`) bij privé, reclame, een automaat, een onbekende afzender, iets ongedaan of beleid uit (`mail/offertewijziging.mjs:60-62`).
- **Gegevens:** geen tabel in deze functies; de aanroeper schrijft `mail_actie`.
- **Toets:** `kantoor/toets-prijsaanvraag.mjs:91-110`.
- **Zekerheid:** `[gecontroleerd]`. Hoe `mail/acties.mjs` `salesgesprek` en `van_leverancier` bepaalt is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `herkenWijziging`, `keurWijziging`, `TYPENR`, `AANPAS` | `mail/offertewijziging.mjs:40`, `mail/offertewijziging.mjs:57`, `mail/offertewijziging.mjs:31`, `mail/offertewijziging.mjs:32` |
| De aanroep | `mail/acties.mjs:304` |
