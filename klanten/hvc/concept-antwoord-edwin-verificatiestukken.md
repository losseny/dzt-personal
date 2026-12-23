# Concept: bevindingen bij de verificatiestukken 10 tot en met 13 voor de HVC-tender

- **Wat het is:** antwoord van Losseny op de vraag van Edwin om stuk 10 tot en met 13 na te lopen: per punt een bevinding met een vraag
- **Aan / cc:** Edwin; cc Dennie, zoals in de draad
- **Reageert op:** [de mail van Edwin van 15 december 2026](mail/2026-12-15-documenten-kwaliteitssysteem-edwin.md), thread-id `1a278fc56504367a`
- **Gelezen** [23 december 2026, Google Drive, map van Edwin]: "10 DZT Procesboek", "11 Testplan met aftekenformulier", "12 Opleverdocument - voorbeeld",
  "13 Maandrapport - voorbeeld", alle vier concept v0.1 van 4 december 2026, zonder opmerkingen.
- **Nagekeken:** het handboek van het portaal (`docs/handboek/README.md`, kopie 22 december 2026: Command alleen voor de eigenaar, het oude Command Center
  uit, Werk voor tickets en projecttaken); `CLAUDE.md` van het portaal (Care-rapport, opleverpagina); de code van Neryx (`period_report.py`: één
  uptimepercentage per locatie uit rode meldingen); de mails over Linear (Dennie, 19 december 2026), NHG (Windows 11 Pro) en de kluis (17 december 2026).
- **Besluiten van Losseny (23 december 2026):** punt voor punt besproken; *"nee niet aan passen maar vertellen over de bevindingen en vragen of het
  klopt"*; 1Password klopt nu (*"voor nu hebben we 1passwoord tot we echt overstappen naar bitwarden"*), als vraag b.
- **Stand:** versie 2, **verstuurd** op 24 december 2026 om 00:05 (Losseny: *"akkoord"*), message-id `1a2a526c43026b78`, in de draad `1a278fc56504367a`

## De mail

Hoi Edwin,

Ik heb stuk 10 tot en met 13 naast elkaar gelegd met hoe we nu werken. Een paar dingen vielen me op; laat maar weten of het klopt.

Procesboek
Linear staat erin als ticketsysteem, met DZT-<ticket> als ordernummer. Service en de projecttaken lopen inmiddels via het portaal, met nummers als SER- en PRO-, en Dennie wil Linear opzeggen. Klopt het dat we daar het portaal moeten noemen? En welk ordernummer geven we leveranciers nu echt mee?

Bij de taken van het team staat het Command Center. Het oude Command Center staat uit, en Command is nu de assistent van Dennie in het portaal. De taken van het team staan in het portaal onder Werk (Projecten en Service). Klopt dat? Dan hoort de schermafdruk bij "Nog open" daar ook vandaan te komen.

Testplan
Bij A4 staat "Windows Server". Bij NHG leveren we Windows 11 Pro. Klopt het sjabloon zo, of is het bedoeld als "Windows volgens het ontwerp"?

In deel A zie ik niets over de beheerpoort (iLO of iDRAC): instellen, standaardwachtwoord wijzigen, firmware bijwerken. Valt dat onder A10, of hoort het er als eigen regel bij?

Bij A13 staat alleen dat Neryx aanmeldt. Na de installatie kijken we ook of het aantal camera's in Neryx klopt met de Management Client; zonder de juiste rol in Milestone meldt de agent wel aan, maar ziet hij geen camera's. Zullen we dat erbij zetten?

Opleverdocument
Het portaal heeft ook een opleverpagina per project, met vinkjes en een digitale handtekening. Is het opleverdocument bedoeld naast die pagina, of komt het daaruit?

Maandrapport
In het voorbeeld staat de beschikbaarheid per onderdeel en een tabel met reactie- en oplostijden per prioriteit tegen het contract. Neryx rekent nu één percentage per locatie uit, en in het Care-rapport van het portaal vind ik tickets en storingen, maar geen tijden tegen het contract. Zullen we het voorbeeld laten aansluiten op wat we nu kunnen, of is het de bedoeling dat we dit voor HVC gaan bouwen?

Alle stukken
Op een paar plekken staat 1Password. Dat klopt nu, maar we gaan waarschijnlijk over naar Bitwarden. Zullen we "de wachtwoordkluis van DZT" schrijven, zodat de stukken dan niet aangepast hoeven te worden? Tenzij het voor HVC belangrijk is om te weten welke kluis we precies gebruiken.

Groet,
Losseny

## Opmerkingen van Losseny

- **Versie 1** (23 december 2026): *"1. goed 2. hoef je er niet per se bij te zetten 3. hoef je niet bij te zetten 4. oke 5. Voeg toe tenzij het belangrijk voor ze is om te weten welke kluis we precies gebruiken"*. Verwerkt in versie 2.
