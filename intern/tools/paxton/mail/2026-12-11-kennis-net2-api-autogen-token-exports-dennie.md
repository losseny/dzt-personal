# Mail: Kennis Net2, API, AutoGen Token en exports vastgelegd in het portaal (11 december 2026)

- **Wat het is:** een kennisdeling van Dennie: wat hij deze week leerde over Paxton Net2 v7, de Local API, de
  Suprema-middleware en exports, met links naar nieuwe en bijgewerkte artikelen in de kennisbank van het DZT-portaal.
- **Van / aan / cc:** van Dennie Zaad; aan Losseny en Jona; geen cc.
- **Datum en tijd:** vrijdag 11 december 2026, 09:17 (Nederlandse tijd; in Gmail 08:17 UTC).
- **Waar het origineel staat:** Gmail van Losseny, onderwerp "Kennis Net2, API, AutoGen Token en exports vastgelegd in het
  portaal", thread-id `1a2642db9f3aa0b5`.
- **Bijlagen:** geen.
- **Opgehaald door:** Claude, 11 december 2026, op verzoek van Losseny ("laten we alles vastleggen").
- **Gewijzigd:** de links liepen via een doorverwijzing van Google (`google.com/url?q=...`); hier staat alleen het echte
  adres. De handtekening is weggelaten. Verder ongewijzigd.
- **Gevraagd:** Dennie vraagt Losseny en Jona de artikelen te lezen (ze staan op **Ongetest**), opmerkingen in het portaal
  te zetten en ideeën voor Neryx in de idee-intake. Geen termijn genoemd.
- **Verwant:** het antwoord van Paxton-support van dezelfde ochtend
  ([2026-12-10-updatepad-net2-vraag-en-antwoord-support.md](2026-12-10-updatepad-net2-vraag-en-antwoord-support.md)): de
  SDK werkt niet meer met v7. Dennie noemt hier de "OEM SDK" bij v7; wat die in v7 nog kan, staat in het eerste artikel
  (niet gelezen door Claude op 11 december 2026). Het Sherpa-dossier: [../../../../klanten/my-sherpa/my-sherpa.md](../../../../klanten/my-sherpa/my-sherpa.md).
- **Waarom het hier staat:** het gaat over Paxton Net2 in het algemeen, niet over één klant (besluit Losseny, 11 december
  2026: alles over Paxton in `intern/tools/paxton/`).

---

> DZ Technologies
>
> Kennisdeling
> Net2 en Suprema: wat we deze week hebben geleerd
>
> Hoi Losseny en Jona,
>
> Deze week hebben we veel geleerd over Paxton Net2 v7, de Local API, de
> Suprema-middleware en exports. Ik heb het vastgelegd in het portaal, zodat
> jullie het kunnen gebruiken voor scripts en voor Neryx (monitoring van het
> hele securitydeel).
>
> Nieuw in de kennisbank
>
>    - *Net2 v7 Local API en OEM SDK:* wat kan wel en wat niet, kaartformaat,
>    Secure Mode, lezen als SYSTEM. Open artikel
>    <https://portal.dztechnologies.dev/kennis/e534f3bf495051176d68e568ea8bc390>
>    - *Suprema Paxton Integration 2.x:* AutoGen Token, auto sync en timed
>    sync, instellingen en logs. Open artikel
>    <https://portal.dztechnologies.dev/kennis/7d82549b336582beae6f8956a79f29e2>
>    - *Vingerafdruk toevoegen vanaf een beheerlaptop:* Enroll Helper
>    (Client), BioMini, firewall, login testen. Open artikel
>    <https://portal.dztechnologies.dev/kennis/05d2b2b0457e8bd01c843368685dcb6a>
>    - *Exporteren en vergelijken:* welk DZT-script waarvoor, werkwijze
>    nulmeting en Compare, gebruikerslijst laten beoordelen. Open artikel
>    <https://portal.dztechnologies.dev/kennis/70787679beee7451b24b991ea9b98c37>
>
> Bijgewerkt
>
>    - *Suprema Paxton Integration 2.x in gebruik nemen:* aangevuld met de
>    lessen uit het veld. Open artikel
>    <https://portal.dztechnologies.dev/kennis/f976d3952c3aca929bd1015aa5291fe6>
>    - *Deuren in bulk hernoemen (DZT-Net2DeviceRename):* al geverifieerd. Open
>    artikel
>    <https://portal.dztechnologies.dev/kennis/33c34ea53bb3bb0afbe20303af3e3f71>
>
> Belangrijkste lessen
>
>    - Deuren hernoemen kan niet via de Local API of OEM SDK; wel via Paxtons
>    stored procedure.
>    - Zonder AutoGen Token krijgt een nieuwe gebruiker zonder kaart geen
>    token, en opent zijn vinger geen deur.
>    - De middleware leest instellingen pas na een herstart van de service.
>    - Auto sync kan stoppen na fouten bij het ophalen van Net2-events; de
>    timed sync is het vangnet. Vraag ligt bij Suprema.
>    - Verwijderingen in Net2 lopen automatisch door naar BioStar en de
>    readers.
>
> Claude-project
>
> Alle scripts (map access-control) en de werknotities staan ook in het
> Claude-project Troubleshoot Helper: Open project
> <https://claude.ai/project/019cbdea-b3e8-72e0-a0b0-31214ec085bc>.
> Lukt openen niet, laat het weten, dan deel ik het project met jullie.
>
> Alle nieuwe artikelen staan op Ongetest. Lees ze door en zet opmerkingen in
> het portaal. Zie je iets voor Neryx, zet het dan in de idee-intake.
> DZ Technologies B.V. · dztechnologies.nl
