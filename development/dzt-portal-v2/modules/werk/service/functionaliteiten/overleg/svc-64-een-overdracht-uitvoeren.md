# SVC-64 Een overdracht uitvoeren (de ronde)

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke vijf minuten voert een ronde elke overdracht uit waarvan de ingangstijd voorbij is en die niet uitgevoerd of gestopt is, ook als de server op de ingangstijd uit stond. Per stuk werk één regel: een tweede ronde draagt niets opnieuw over en werk dat intussen dicht is of door een ander is overgenomen, wordt niet aangeraakt (`werk/overleg.mjs:9-11`, `werk/overleg.mjs:84-88`).
- **Stand in v1:** achter de flags `werk.schrijver` (beginwaarde false, `migraties/1091-werk-schrijver.sql:6`) en `werk.overdracht` (beginwaarde true, `migraties/1168-service-los.sql:68-69`); met een van beide uit geeft de ronde `uit` (`werk/overleg.mjs:18`, `werk/overleg.mjs:90`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; de ronde. De audit heeft geen actor (`id: null`); de gebeurtenis in het werklog staat op naam van wie de overdracht maakte (`werk/overleg.mjs:114-117`).
- **Schermen:** geen eigen scherm; het resultaat staat in `#overdracht` (SVC-63): na de uitvoering het aantal overgedragen stukken en wat nog open op de collega staat (`werk/scherm.js:3442`).
- **Routes, functie of taak:** achtergrondtaak `werk-overdracht`, elke `5 * 60e3` ms (`server.mjs:2155-2159`, commentaar `server.mjs:2143-2144`); `overdrachtRonde` (`werk/overleg.mjs:89-134`), die `voorvertoning` gebruikt voor het voorstel (`werk/overleg.mjs:98`).
- **Regels:**
  - De ronde neemt de overdrachten met `ingang` voorbij, niet uitgevoerd en niet gestopt, op volgorde van id; elke overdracht in een eigen transactie met `FOR UPDATE`; een fout draait die overdracht terug en de volgende ronde probeert opnieuw (`werk/overleg.mjs:92-97`, `werk/overleg.mjs:128-131`).
  - Wat al een regel heeft in `werk_overdracht_regel` en weer bij de collega staat, wordt overgeslagen (`werk/overleg.mjs:99`, `werk/overleg.mjs:102`). Werk zonder ontvanger telt als `zonder_ontvanger` (`werk/overleg.mjs:103`).
  - Geschreven wordt alleen als de collega op dat moment nog eigenaar is en het werk nog open staat: een ticket of dev-item krijgt een nieuwe eigenaar; een projecttaak ook, met `nog_naar_notion`; een project krijgt een nieuwe `leider_id`; een terugkerend sjabloon een nieuwe eigenaar. Elke wijziging verhoogt `row_version`. Raakt de update niets, dan telt het stuk als overgeslagen (`werk/overleg.mjs:104-111`).
  - Per overgedragen stuk een regel met resultaat `overgedragen` en de reden van het voorstel; bij een werkitem een interne `gebeurtenis` in `werkbericht`; audit `werk.overgedragen` (`werk/overleg.mjs:112-117`).
  - Elk geraakt project krijgt één keer een nieuwe `row_version`, niet per taak (`werk/overleg.mjs:120-121`).
  - Blijft er werk zonder ontvanger, dan is de overdracht niet klaar (stand `deels`) en krijgt de maker een inboxmelding met de vaste sleutel `overdracht:<id>:zonder`; anders krijgt de overdracht `uitgevoerd` (`werk/overleg.mjs:122-127`).
  - Het antwoord van de ronde is `uit`, `niets`, `ok` of `fout` met per overdracht alleen het id, de stand, de tellingen en een foutcode van hooguit 40 tekens (`werk/overleg.mjs:127-133`). Het log schrijft alleen als er overdrachten waren (`server.mjs:2157`).
  - Gevolg buiten deze ronde: na een uitgevoerde overdracht maakt een automatische bron (`teamticket`, `terugkerend`, `mail`, `intake`, `storing`) geen nieuw ticket meer op naam van die collega; `maakTicket` zet het dan zonder eigenaar (`werk/routes.mjs:99-102`, zie SVC-10).
- **Gegevens:** schrijft `werkitem`, `projectstap`, `project`, `werk_terugkerend`, `werk_overdracht_regel`, `werk_overdracht`, `werkbericht`, `audit_event`; roept `inbox_meld` aan; leest wat `voorvertoning` leest (SVC-63).
- **Toets:** `werk/toets-service.mjs` (blok "De overdracht met een testklok: voor de grens, op de grens, gemist, herhaald", `werk/toets-service.mjs:264`; `overdrachtRonde` wordt geïmporteerd op `werk/toets-service.mjs:15`).
- **Zekerheid:** `[gecontroleerd]`. Tot 21 december 2026 beschreven in de module projecten als PRJ-54.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `overdrachtRonde`, `OVERDRACHT_VLAG` | `werk/overleg.mjs:89`, `werk/overleg.mjs:18` |
| `elke('werk-overdracht', …)` | `server.mjs:2155` |
| Geen automatisch ticket na een overdracht | `werk/routes.mjs:99-102` |
| tabel `werk_overdracht_regel` | `migraties/1168-service-los.sql:57-67`, `migraties/1186-overdracht-leider-heropen.sql:5-6` |
