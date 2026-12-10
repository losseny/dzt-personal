# Bron: Paxton, "Software updates Net2 & Paxton10" (pagina) en "Stappenplan Net2 en Paxton10 updaten" (PDF)

- **Wat het is:** de supportpagina van Paxton over software-updates en de PDF met het stappenplan die erbij hoort.
- **Waar:** https://www.paxton-access.com/nl/technische-support/software-updates-net2-paxton10/ en
  https://www.paxton-access.com/wp-content/uploads/2021/10/Stappenplan-Net2-en-Paxton10-Updaten.pdf (PDF uit 2021).
  De PDF staat ook hier: [2026-12-10-paxton-stappenplan-net2-en-paxton10-updaten.pdf](2026-12-10-paxton-stappenplan-net2-en-paxton10-updaten.pdf).
- **Aangeleverd door:** Losseny, 10 december 2026 (link); opgehaald door Claude (pagina via een agent, PDF zelf gelezen).
- **Let op:** de pagina zegt nog dat v7 "in Q1 2026 beschikbaar komt"; mogelijk verouderd.

## Uit de PDF (Net2-deel, letterlijk overgenomen waar het telt)

- Vooraf: compatibiliteit van pc en Windows nakijken; administratorrechten; antivirus uit.
- **Applicaties of integraties:** "Deze kunnen namelijk tegen een specifieke versie SDK/API van Net2 geschreven zijn
  waardoor deze mogelijk niet compatible zijn met een nieuwere Net2 software versie. [...] Neem voor het updaten contact op
  met de leverancier van de integratie software. Mocht de applicatie geïnstalleerd zijn op dezelfde server als de Net2
  software dan dient de applicatie te worden afgesloten alvorens u begint met updaten."
- **Firmware:** na de update krijgen de controllers nieuwe firmware; "Tijdens het firmware update proces op de specifieke
  controller is het tijdelijk NIET mogelijk de deur te openen met een kaart of tag."
- Vooraf nakijken dat alle deuren online zijn (groen vinkje) en dat er geen "ACU offline en reageert niet" in het log staat.
- **Stappenplan Net2** (samengevat; volledige tekst in de PDF, pagina 3 en 4):
  1. Create copy ("Creëer kopie") op het tabblad Database, veilig wegzetten.
  2. Foutmelding bij de kopie (actieve koppeling of geen administratorrechten): "Ga NIET verder [...] neem contact op met
     onze support afdeling."
  3. Configuration Utility, tabblad TCP/IP: elke controller uitvinken, "Uitvoeren"; de server herstart, de controllers
     gaan offline.
  4. In de client nakijken dat alle deuren offline zijn (rode kruizen).
  5. "Activeer installateursmode" op het tabblad Algemeen moet aan staan.
  6. (Paxlocks en Nano: Net2Air Bridge uitvinken.)
  7. Zo wordt de firmware niet direct na de update verstuurd.
  8. Eventueel de netwerkkaart van de pc uitschakelen.
  9. Updaten; de installatie kan over de bestaande versie. "Neem contact op met de Paxton support afdeling wanneer er wordt
     ge-update vanaf een Net2 versie: 2, 3, of 4. Hiervoor kunnen een aantal tussenstappen gelden."
  10. Ook de clients bijwerken.
  11. Net2 starten en de instellingen nakijken.
  12. Dan de controllers weer verbinden; de firmware wordt bijgewerkt en de deuren zijn tijdelijk buiten gebruik.
  13. Belangrijke deuren moeten altijd open kunnen.
  14. De netwerkkaart weer aan.
  15. Eventueel controller voor controller weer aanvinken en "Uitvoeren".
  16. TCP/IP-controllers krijgen de firmware nagenoeg tegelijk; RS485 één voor één, tot 15 minuten per controller.
  18. Nakijken of alle deuren online komen (kolom "Status").
  19. "Onderbreek de firmware update op de deurcontrollers in géén geval door bijvoorbeeld de server/ PC te herstarten, de
      spanning te onderbreken etc."
  20. Een kaart aanbieden en kijken of er events binnenkomen.
- **Support:** "support@paxton-benelux.com of telefonisch voor Nederland: +31 (0) 76 3333 999 voor België: +32 (0) 784 85 147."

## Van de pagina (via een agent; niet zelf nagelezen)

- Bij de update naar 6.6 tot en met 6.7 SR3 gaat de database van SQL 2012 Express naar 2017 Express; vanaf 6.7 SR4 naar
  2022 Express. "Het is niet mogelijk om een andere versie van SQL te gebruiken."
- Vanaf 6.7 SR1 is het standaard SSL-certificaat voor de API weg; anders werkt een API-integratie niet meer.
- Net2 v7 installeert niet als er Net2 Classic-controllers zijn (bij de Sherpa: twee Net2 plus).
- Compatibiliteit: de tekst noemt Windows 10 64-bit en Windows 11 voor de huidige versie; de tabel noemt bij v7 alleen
  Windows 10. Navragen.
- Niet op de pagina: de stappen van 6.00 naar v7, downloadlinks (software via het Paxton Portal met installateurscode),
  Lite in v7, OEM- of Local API-compatibiliteit van v7.
