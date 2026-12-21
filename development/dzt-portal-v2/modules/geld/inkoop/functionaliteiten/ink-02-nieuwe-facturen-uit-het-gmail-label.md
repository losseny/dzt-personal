# INK-02 Nieuwe facturen uit het Gmail-label

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de labelronde zoekt in de Gmail van de eigenaar alle berichten met het label `Administratie/- Niet betaalde Facturen`. Elk
  gesprek dat nog geen rij heeft, wordt een inkoopfactuur op Nieuw. Gmail wordt alleen gelezen.
- **Stand in v1:** sleutel `inkoopfactuur` in `mail_actie_beleid`: `uit` doet niets, `schaduw` legt rijen vast die nergens te zien
  zijn, `aan` maakt ze zichtbaar (`inkoop/inkoop.mjs:113-114`, `inkoop/inkoop.mjs:127`). Beginwaarde `schaduw`
  (`migraties/1059-inkoopfactuur.sql:35`).
- **Wie:** geen gebruiker; de taak `inkoop-label`, of de knop Nu verversen (INK-04).
- **Schermen:** geen eigen scherm; het resultaat staat in het overzicht (INK-07).
- **Routes, functie of taak:** `labelRonde` (`inkoop/inkoop.mjs:112-179`, het deel nieuw: 119-153); taak `inkoop-label`
  (`server.mjs:1965-1969`).
- **Regels:**
  - Zonder eigenaar of zonder `gmail.zoekGesprekken`: status `geen_gmail` (`inkoop/inkoop.mjs:115`).
  - Eens per drie dagen (`RONDE_MS = 3 * 864e5`), gemeten vanaf `instelling` `inkoop_label`.`laatste`; met `forceer` meteen
    (`inkoop/inkoop.mjs:101`, `inkoop/inkoop.mjs:116-117`). De timer tikt elk uur (`server.mjs:1965`).
  - De zoekopdracht is `LABEL_ZOEK` (`inkoop/inkoop.mjs:100`). `zoekGesprekken` gooit als Gmail meer dan tien pagina's van 500
    geeft, zodat een onvolledige lijst nooit als "label weg" telt (`gmail.mjs:245-258`).
  - Alleen thread- en bericht-ids van 1 tot 40 hexadecimale tekens tellen (`inkoop/inkoop.mjs:121`).
  - Een gesprek met een rij: alleen `label_gezien_op`, `label_nog_aan` (waar als de rij al op Betaald staat) en de schaduw (alleen van
    schaduw naar zichtbaar) worden bijgewerkt (`inkoop/inkoop.mjs:130-134`).
  - Een nieuw gesprek: van de laatste tien berichten worden de kopregels gelezen; het oudste bericht dat niet van het eigen domein komt,
    geeft leverancier, domein, onderwerp en datum (`inkoop/inkoop.mjs:137-142`; `kop` in `gmail.mjs:260-272`).
  - Staat hetzelfde gesprek in de lokale mail van de eigenaar en heeft een rij uit de weging (INK-01) nog geen Gmail-gesprek, dan wordt
    die rij overgenomen in plaats van een nieuwe rij (`inkoop/inkoop.mjs:143-146`). Anders een nieuwe rij met `bron` `label`
    (`inkoop/inkoop.mjs:147-151`).
  - Eén rij per Gmail-gesprek (`gmail_thread_id` uniek, `migraties/1233-inkoop-label.sql:7`).
  - Aan het eind wordt `inkoop_label`.`laatste` gezet (`inkoop/inkoop.mjs:176-177`). Het log bevat alleen tellingen (`server.mjs:1967`).
- **Gegevens:** leest `mail_actie_beleid`, `instelling`, `mail_threads`, `mailboxes`; schrijft `inkoopfactuur`, `instelling`.
- **Toets:** `inkoop/toets.mjs:256-307` (labelronde).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `labelRonde` | `inkoop/inkoop.mjs:112` |
| `LABEL_ZOEK`, `RONDE_MS` | `inkoop/inkoop.mjs:100-101` |
| Taak `inkoop-label` | `server.mjs:1965` |
| `zoekGesprekken`, `kop` | `gmail.mjs:249`, `gmail.mjs:260` |
