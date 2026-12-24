# Opbouw: jobs die door veel rijen lopen

> **Status:** `findAllStream` komt er niet (besluit Losseny, 24 december 2026); de aanpak voor jobs is een voorstel van Claude
> **Bijgewerkt tot:** 24 december 2026

**Stand:** er is niets gebouwd. Opnieuw bekijken als er een grote export komt.

**Waarom dit bestand bestaat:** Losseny plakte op 24 december 2026 de methode `findAllStream`, die per pagina door een hele tabel loopt, en
vroeg: *"zou dit een mooie toevoeging kunnen zijn?? Misschien voor jobs en in het algemeen??"*

## Besluit van Losseny (24 december 2026)

*"als je al kijkt naar jobs die er al zijn is denk je dan dat we dit gaan gebruiken zo ja doe maar als er een betere manier is dan hoor ik het
graag, zo niet dan hoeft het niet"*. Claude keek naar de jobs van v1 en verwacht niet dat we het gaan gebruiken. Daarop: *"oke leg deze dingen
vast i dzt personal"*.

## Gevonden door Claude (24 december 2026)

Bron: `~/Projects/dzt-portal`, branch `module-1-uren`, commit `004138f1`, en de
[inventaris van achtergrondtaken](../../v1/inventaris/achtergrondtaken.md) (93 namen).

- De gelezen jobs werken in vaste rondes en pakken een beperkt aantal rijen dat nog niet verwerkt is. Voorbeelden: `mail/acties.mjs:249` en
  `werk/push.mjs:31` (elk hooguit 50). `[gecontroleerd]`
- Bij het zoeken in alle `.mjs`-bestanden kwam geen job naar voren die per pagina door een eigen tabel loopt. Niet alle 93 jobs zijn zelf
  gelezen. *Waarschijnlijk* is er dus geen.

## Voorstel van Claude voor jobs in v2 (24 december 2026)

| Situatie | Aanpak |
|---|---|
| Iets doen per rij, zoals een mail sturen | een ronde zoekt wat nog moet en zet per rij een kleine job in de wachtrij; mislukt er een, dan gaat alleen die opnieuw |
| Alle rijen dezelfde wijziging geven, zoals opruimen | één opdracht aan de database, zonder de rijen op te halen |
| Een grote export | in groepen door de tabel, verder vanaf het laatste `id` |

## Waarom verder vanaf het laatste `id` en niet per pagina

- Verwerkt een job 20 open rijen en zijn ze daarna niet meer open, dan schuift de rest op. Pagina 2 slaat dan 20 rijen over.
- `findAllStream` geeft geen volgorde mee. Sorteert `findAll` zelf niet, dan kan een rij dubbel komen of ontbreken.
- Het totaal wordt per pagina opnieuw geteld.
- Zo'n methode controleert geen rechten, want een job heeft geen gebruiker. Maak hem `protected`, zodat een controller hem niet kan gebruiken.

Rijen die tijdens het lopen worden toegevoegd kunnen buiten die ronde vallen.

## Logboek

- **24 december 2026** (Losseny vroeg en besloot; Claude zocht uit en schreef): eerste versie.
