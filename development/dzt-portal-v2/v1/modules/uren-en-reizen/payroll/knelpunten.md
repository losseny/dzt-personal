# Payroll: knelpunten

**Module:** [Payroll](payroll.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Waarnemingen, zonder oplossing.

1. **Wie meetelt staat hard in de code.** `PER_UUR` is een lijst e-mailadressen in de code; iemand erbij of eraf is een wijziging van
   de code (`payroll/payroll.mjs:25`). Ook het adres van het salarisbureau staat hard (`payroll/payroll.mjs:24`) en daarnaast apart in de
   instelling van Declaraties (`migraties/1321-declaratie-akkoord.sql:30`). Twee plekken voor hetzelfde adres kunnen uit elkaar lopen.
2. **Training en school herkend op naam en tekst.** Training is een taak met een vaste naam (`payroll/payroll.mjs:28`); een schooldag is
   het woord `school` in de notitie (`payroll/payroll.mjs:32`). Een andere schrijfwijze telt anders. Het commentaar noemt zelf dat dit
   kan missen (`payroll/payroll.mjs:31`).
3. **Na het voorstel geen bijwerking.** Heeft de maand een voorstel, dan doet de ronde niets meer (`payroll/payroll.mjs:164`,
   `payroll/payroll.mjs:189`). Uren, ritten of een nieuwe medewerker na de 17e komen niet meer in de voorstellen van die maand en ook
   niet in die van de volgende maand, want die telt een andere periode (`payroll/payroll.mjs:158`).
4. **Uren tellen mee zonder goedkeuring.** Het rekenen kijkt niet naar de weekstand (`payroll/payroll.mjs:169-172`). Alleen bij het
   vanzelf naar Gmail zetten komt er een waarschuwing (`payroll/payroll.mjs:267-268`); bij het voorstel in Command en bij Zet in Gmail
   op eigen klik niet.
5. **De waarschuwing kan mee naar de ontvanger.** Ze staat in de tekst van het concept, ook aan het salarisbureau, met namen en weken,
   en gaat alleen weg als de eigenaar haar met de hand weghaalt (`payroll/payroll.mjs:230-231`, `payroll/payroll.mjs:268`).
6. **Eén poging, geen melding.** Een mislukte Gmail-poging komt nooit opnieuw (`payroll/payroll.mjs:249-253`); de uitkomst staat alleen in
   `gmail_auto` en in het serverlog (`server.mjs:2038`). Een melding aan de eigenaar is in de gelezen code niet gevonden `[onbekend]`.
   Ook een poging die op `bezig` bleef staan na een herstart, komt niet terug (`payroll/payroll.mjs:249`).
7. **Gmail hangt aan de maandronde.** Gooit `payrollRonde` een fout, dan loopt `naarGmail` in die ronde niet (`server.mjs:2034-2037`).
   Ontbreekt de gebruiker van de eigenaar, dan leest `payrollRonde` `eigenaar.id` van een lege waarde (`server.mjs:2034`,
   `payroll/payroll.mjs:166`); wat het register dan vastlegt, is niet gelezen `[onbekend]`.
8. **Halve ronde en dezelfde sleutel.** Het commentaar zegt dat een nieuw voorstel met andere uren onder dezelfde sleutel botst
   (`idempotency_conflict`) (`payroll/payroll.mjs:188`). Komt een voorstel wel in DZT Mail maar wordt de `draft_id` niet opgeslagen
   (`payroll/payroll.mjs:200`, `payroll/payroll.mjs:211`), dan probeert de volgende ronde het met dezelfde sleutel opnieuw. Of dat dan
   botst of hetzelfde concept teruggeeft, is niet gelezen `[onbekend]`.
9. **Km met en zonder vergoeding door elkaar.** Een rit met km zonder tarief en een vervoer buiten `ZONDER_TARIEF` telt mee in
   `km_hm` maar niet in `zonder_tarief_hm` en krijgt geen vergoeding (`payroll/payroll.mjs:68-72`). Zo'n rit staat dan in de km van het
   salarisbureau zonder bedrag (`payroll/payroll.mjs:145`). `rit_tarief` kent in migratie 016 alleen `eigen_auto`, `zaak_auto` en
   `anders` (`migraties/016-ritten.sql:32`), `rit` ook `ov`, `fiets_lopen` en `meegereden` (`migraties/016-ritten.sql:12`). Of zulke ritten
   met km voorkomen, is `[onbekend]`. De Totaal-rij van de medewerker telt alle km, die van het salarisbureau alleen km met tarief
   (`payroll/payroll.mjs:133`, `payroll/payroll.mjs:145`).
10. **`bron = 'ai'` op een regel.** Het voorstel krijgt `bron = 'ai'` terwijl er geen model aan te pas komt (`payroll/payroll.mjs:155`,
    `payroll/payroll.mjs:8`). Wat `bron` in DZT Mail verder stuurt, is niet gelezen `[onbekend]`.
11. **De waarschuwing zonder nieuwe revisie.** `body_text` wordt aangepast zonder `revision` te verhogen (`payroll/payroll.mjs:268`),
    terwijl DZT Mail per revisie één Gmail-concept bijhoudt (`mail/naar-gmail.mjs:7-8`, `mail/naar-gmail.mjs:86`). Of dat hier gevolgen
    heeft, is `[onbekend]`: het gebeurt alleen bij een concept dat nog `local_only` is (`payroll/payroll.mjs:265`).
12. **Commentaar en code lopen uiteen** op bonnen, de startdag en Gmail; zie [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md).
