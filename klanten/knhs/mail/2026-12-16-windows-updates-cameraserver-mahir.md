# Mails: Windows-updates op de cameraserver van KNHS (16 december 2026)

- **Wat het is:** Mahir stemt de beveiligingsupdates af met de IT-partij; Martin voert ze dezelfde avond uit
- **Van / aan / cc:** Mahir en Martin Holterman (Holterman-ict); cc Dennie, Jona, Losseny en vanaf 2) Jiri de Jong (KNHS)
- **Datum en tijd:** woensdag 16 december 2026: 1) 15:56; 2) 17:59; 3) 18:50; 4) 20:51 (UTC: een uur eerder)
- **Waar het origineel staat:** Gmail, onderwerp "KNHS-VIDEO-1: Windows-updates installeren en herstart", thread-id `1a27f5b1a5ed2dd2`
- **Bijlagen:** geen (alleen een logo)
- **Opgehaald door:** Claude, 17 december 2026, op verzoek van Losseny (*"haal mijn mails van deze week op"*)
- **Weggelaten:** handtekeningen en geciteerde eerdere mails
- **Waarom het hier staat:** de cameraserver is bijgewerkt; van belang voor SER-888 (Neryx installeren bij KNHS, op naam van Losseny)

## De mail (letterlijk)

### 1. Mahir, 15:56

Hoi Martin,

Op de cameraserver van KNHS staan een paar beveiligingsupdates open die we graag willen installeren:
- .NET Framework (CVE-2026-142748)
- IIS (CVE-2026-105519)
- de Windows- en .NET-updates van november en december

Dit gaat via Windows Update. Daarna moet de server opnieuw opstarten. Tijdens de herstart neemt Milestone een paar minuten niets op.

Twee vragen:
1. Beheren jullie Windows Update op deze server, of mogen wij de updates zelf installeren?
2. Wanneer komt een herstart jullie het beste uit? Ik zou het graag zo snel mogelijk doen, het liefst nog deze week.

Als jullie de updates liever zelf doen, is dat ook goed. Laat dan even weten wanneer, dan kan ik daarna controleren of Milestone weer goed draait.

### 2. Martin, 17:59

Hi Mahir,

Deze updates heb ik voor deze avond op de planning staan. Schikt het jou vanavond nog om te checken of eea goed up is na de tijd?
De update start rond 19.00. Dan pak ik ook de onderliggende hardware mee. Ik verwacht dat de server weer up is rond 20.00

### 3. Mahir, 18:50

Hoi Martin,

Bedankt dat je het zo snel kon oppakken. Dat komt prima uit. Na 20:00 kijk ik even of de server weer up is en of Milestone goed draait. Ik laat je daarna weten hoe het eruitziet.

### 4. Mahir, 20:51

Hoi Martin,

Ik heb de server net gecontroleerd. Alles draait weer normaal, Milestone en SQL zijn netjes opgestart en ik zie geen fouten na de herstart.

Bedankt voor het uitvoeren van de updates.

(Dennie reageerde om 20:52 met een duim omhoog.)
