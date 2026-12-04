Je bent een ervaren embedded software engineer gespecialiseerd in ESP32-S3, MicroPython, UART-sensoren en grafische interfaces.

Bouw de software voor ons Aliens M314 Motion Tracker-project.

Lees eerst alle bestanden in docs/hardware. Gebruik de daarin geverifieerde hardwareconfiguratie. Raadpleeg bij twijfel opnieuw de officiële documentatie.

## Hardware

- LilyGO T-HMI ESP32-S3 H605.
- ST7789V TFT-display, 320 × 240.
- XPT2046 resistief touchscreen.
- HLK-LD2450 mmWave-radarsensor, UART op 256000 baud.
- In de eerste versie USB-voeding, later 18650-batterij.

## Programmeertaal

Gebruik MicroPython.

De applicatie moet zo veel mogelijk in gewone Python geschreven zijn. Gebruik bestaande bewezen hardwaredrivers waar nodig, maar voorkom onnodige complexiteit.

Onderzoek deze displaydrivers:
- https://github.com/russhughes/thmi_py
- https://github.com/russhughes/s3lcd

Kies de meest geschikte oplossing voor ons exacte bord, rekening houdend met compatibiliteit, geheugengebruik, installatiemethode en snelheid.

Als een aangepaste MicroPython-firmware nodig is, documenteer dat expliciet. Vermeld de exacte firmwarebron en versie.

## Gewenste functionaliteit

### 1. Radarsensor

Implementeer een robuuste UART-driver voor de HLK-LD2450.

- Verwerk binaire berichten volgens het officiële protocol.
- Controleer framing en berichtlengte.
- Ondersteun onvolledige UART-reads.
- Synchroniseer opnieuw na corrupte gegevens.
- Decodeer X- en Y-coördinaten, snelheid en overige beschikbare targetinformatie.
- Ondersteun maximaal drie targets.
- Verwerk negatieve coördinaten correct.
- Maak onderscheid tussen geldige detecties en lege targetslots.
- Houd communicatie- en parsefouten bij.
- Gebruik de officiële datasheet als bron, niet gegokte protocolstructuren.

### 2. Motion tracker-interface

Maak een interface die herkenbaar is als de M314 Motion Tracker uit Aliens.

Visuele stijl:
- Zwarte of zeer donkere achtergrond.
- Felgroene radarlijnen.
- Halfronde radar met oorsprong onderaan het scherm.
- Concentrische afstandsbogen.
- Bewegende witte of lichtgroene detectiestippen.
- Duidelijke afstandsweergave van het dichtstbijzijnde target.
- Kleine statusindicatoren.
- Subtiele nagloei- en fading-effecten.

De radarsweep beweegt van binnen naar buiten, zoals in de film. De sweep is in de eerste versie een grafisch effect en mag de werkelijke sensormetingen niet blokkeren.

Gebruik zoveel mogelijk dirty-region rendering, gedeeltelijke redraws of een andere efficiënte tekentechniek.

Vermijd onnodig volledige schermupdates.

### 3. Beweging en targets

- Projecteer X/Y-coördinaten correct naar het scherm.
- Respecteer de werkelijke detectiehoek en het effectieve bereik van de LD2450.
- Maak bereik en schaal configureerbaar.
- Toon maximaal drie targets tegelijk.
- Gebruik lichte filtering om trillende stippen te verminderen.
- Laat verdwenen targets kort vervagen.
- Toon wanneer geen targets worden gevonden.

Voorkom dat de interface fictieve objecten als echte detecties presenteert.

### 4. Bediening

Ondersteun indien praktisch:
- Touchbediening voor bereik en instellingen.
- Een schakelbare debugmodus.
- Een overzicht met aantal targets, dichtstbijzijnde afstand en UART-status.
- Automatisch herstel bij tijdelijke communicatiefouten.

Zorg dat de kernfunctionaliteit ook zonder werkend touchscreen functioneert.

### 5. Simulator

Implementeer een simulator waarmee je het systeem volledig kunt testen zonder aangesloten radar.

De simulator moet:
- Nul tot drie bewegende targets kunnen genereren.
- Ook stilstaande targets en verdwijnende targets simuleren.
- Dezelfde data-interface gebruiken als de echte sensor.
- Expliciet de tekst DEMO tonen wanneer de simulatie actief is.

### 6. Architectuur

Gebruik een eenvoudige modulaire structuur, bijvoorbeeld:

src/
- main.py
- config.py
- radar/
  - ld2450.py
  - parser.py
  - models.py
  - simulator.py
- display/
  - screen.py
  - renderer.py
  - theme.py
- app/
  - tracker.py
  - filtering.py

Je mag deze structuur aanpassen als dat de oplossing eenvoudiger maakt.

Gebruik geen zware desktop-Python-afhankelijkheden.

Gebruik geen onnodige threads. Kies een eventloop of eenvoudige niet-blokkerende updatecyclus.

### 7. Tests

Maak unit tests voor de protocolparser en coördinatentransformaties die op een gewone pc onder CPython uitgevoerd kunnen worden.

Test ten minste:
- Complete geldige berichten.
- Gefragmenteerde berichten.
- Meerdere berichten in één read.
- Corrupte headers.
- Ongeldige berichtlengtes.
- Negatieve coördinaten.
- Nul, één, twee en drie targets.
- Verloren detecties.
- Schermcoördinaten buiten bereik.

Gebruik fixtures met bekende officiële protocolvoorbeelden, aangevuld met duidelijk gemarkeerde synthetische testdata.

### 8. Documentatie

Maak:
- README.md
- docs/software/architecture.md
- docs/software/installation.md
- docs/software/configuration.md
- docs/software/testing.md

## Belangrijke eisen

- Vermijd magic numbers.
- Gebruik constants voor GPIO's, displayinstellingen en radarparameters.
- Gebruik alleen geverifieerde GPIO's uit docs/hardware.
- Houd de radarparser onafhankelijk van de displaydriver.
- Het programma moet zelfstandig kunnen starten na het inschakelen van de ESP32.
- Een ontbrekende radarsensor mag niet tot een crash of oneindig blokkerende read leiden.
- Zorg voor duidelijke diagnostische logging via USB.
- Gebruik geen niet-bestaande MicroPython-API's of desktop-only modules.

## Werkwijze

1. Onderzoek de hardwaredocumentatie en beschikbare libraries.
2. Maak een kort implementatieplan.
3. Implementeer de radarparser en tests.
4. Implementeer de displaydriverintegratie.
5. Bouw de interface en simulator.
6. Integreer de echte sensor.
7. Draai alle tests die zonder fysieke hardware kunnen worden uitgevoerd.
8. Documenteer wat nog op het echte bord getest moet worden.

Voer de implementatie daadwerkelijk uit, in plaats van alleen voorbeeldcode te beschrijven.

Schrijf alle documentatie in het Nederlands en codecommentaar waar zinvol in het Engels.