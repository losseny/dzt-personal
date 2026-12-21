# ORD-17 Inkoopstatus vanzelf bij bestellen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zet de eigenaar het bestelvoorstel van de PO-regel (ORD-25) in Gmail, dan gaan de inkoopregels van die leverancier in het project van de offerte van 1 of 2 naar 3 (besteld).
- **Stand in v1:** schaduw: achter de beleidssleutel `orders.inkoopstatus` in `mail_actie_beleid`, beginwaarde `schaduw` (`migraties/1157-orders-inkoopstatus.sql:19`). In de schaduw wordt alleen vastgelegd wat er zou gebeuren (`orders/inkoopstatus.mjs:95`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; volgt op de klik van de eigenaar op Zet in Gmail; niet bij het agent-account (`mail/routes.mjs:871-873`).
- **Schermen:** geen eigen scherm; in Orders de regel "vanzelf op besteld gezet" of "zou op besteld gaan (schaduw)" (ORD-19).
- **Routes, functie of taak:** `bijBestelling` (`orders/inkoopstatus.mjs:114-118`), aangeroepen na Zet in Gmail in `mail/routes.mjs:873`; de kern is `zetInkoopstatus` (`orders/inkoopstatus.mjs:56-111`).
- **Regels:**
  - Alleen een concept met `voorstel = 'po'` dat via `po_order.draft_id` aan een offerte uit het portaal hangt; anders niets (`orders/inkoopstatus.mjs:115-117`).
  - Beleid `uit` of onbekend: niets en niets vastgelegd (`orders/inkoopstatus.mjs:58-59`).
  - Eén tegelijk via een advisory lock (`orders/inkoopstatus.mjs:63`).
  - Niets met een code als het project ontbreekt (`geen_project`) of is afgerond (`project_afgerond`) (`orders/inkoopstatus.mjs:70-71`).
  - Welke regels: open projecttaken met orderstatus 1 tot en met 4 die niet klaar zijn, waarvan het veld Leverancier uit de tabel in de omschrijving past op de namen van de leverancier achter het adres (maildomein, `LEVERANCIERS`, `offerte_inkoop`) (`orders/inkoopstatus.mjs:32-42`, `orders/inkoopstatus.mjs:76-79`, `orders/inkoopstatus.mjs:87`).
  - Een open regel zonder Leverancier telt alleen als het project in totaal één inkoopregel heeft; anders `geen_leverancier` (`orders/inkoopstatus.mjs:81-86`).
  - Geen passende regel: `geen_regel`; alles staat al zo ver: `al_verder` zonder vastlegging (`orders/inkoopstatus.mjs:88-92`).
  - Alleen omhoog en nooit klaar; vers gelezen met `FOR UPDATE`, alleen `orderstatus`, `gewijzigd`, `nog_naar_notion` en `row_version`; teruggelezen; audit `order.inkoop_vanzelf` zonder actor (`orders/inkoopstatus.mjs:100-103`).
  - Eén keer per concept en stap: de sleutel `besteld:<concept>:<stap>` in `order_inkoop_actie` is uniek; ook na Ongedaan niet opnieuw (`orders/inkoopstatus.mjs:64-65`, `orders/inkoopstatus.mjs:99`).
  - Hooguit `MAX_PER_DAG` (20) wijzigingen per dag; daarna code `daglimiet` (`orders/inkoopstatus.mjs:22`, `orders/inkoopstatus.mjs:96-98`).
  - Is het project intussen afgerond, dan gaat alles terug (`orders/inkoopstatus.mjs:106-107`).
  - Een fout raakt het concept in Gmail niet (`mail/routes.mjs:871-873`).
- **Gegevens:** leest `mail_actie_beleid`, `mail_drafts`, `po_order`, `offerte`, `project`, `projectstap`, `werkitem`, `offerte_inkoop`; schrijft `order_inkoop_actie`, `projectstap`, `project`, `audit_event`.
- **Toets:** `orders/toets.mjs:579-778`.
- **Zekerheid:** `[gecontroleerd]`; `LEVERANCIERS` niet gelezen. `orderTabel` (`klanten/inkoop.mjs:22-35`, sinds 21 december 2026 deel van deze module) is op 21 december 2026 gelezen en beschreven in [ORD-04](../overzicht/ord-04-signalen-let-op.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bijBestelling`, `zetInkoopstatus`, `leverancierNamen`, `pastOp`, `kaal` | `orders/inkoopstatus.mjs:114`, `orders/inkoopstatus.mjs:56`, `orders/inkoopstatus.mjs:32`, `orders/inkoopstatus.mjs:42`, `orders/inkoopstatus.mjs:28` |
| De aanroep na Zet in Gmail | `mail/routes.mjs:873` |
