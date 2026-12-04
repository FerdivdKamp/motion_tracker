Je bent een ervaren embedded hardware engineer. We bouwen een draagbare, functionerende motion tracker geïnspireerd op de M314 Motion Tracker uit de film Aliens (1986).

Dit project bestaat uit drie fasen:
1. Hardware en bouwinstructies (deze opdracht).
2. MicroPython-software.
3. Installatie, hardwaretests en integratie.V

## Beschikbare hardware

- LilyGO T-HMI ESP32-S3 H605, 2,8-inch ST7789V TFT-display, 320 × 240, resistief touchscreen (XPT2046).
- Hi-Link HLK-LD2450, 24GHz-mmWave-radarsensor, UART, maximaal drie targets.
- Keyestudio USB-C-breadboardvoeding (5V / 3,3V).
- Breadboard met 400 contacten.
- DuPont male-male-kabels.
- Grove–DuPont-verloopkabel.
- Meegeleverde JST-ZH-naar-DuPont-female-kabel van de LD2450.
- USB-C-kabels.

Voor de latere batterijversie:
- Keeppower beveiligde 18650 Li-ion 2600mAh.
- 18650-batterijhouder met losse draden.
- Mini-DC-DC 5V-step-upconverter, maximaal 480mA.

## Opdracht

Onderzoek de officiële hardwaredocumentatie en ontwerp een volledig soldeervrije prototypeopstelling.

Gebruik als primaire bronnen:
- https://github.com/Xinyuan-LilyGO/T-HMI
- https://www.tinytronics.nl/nl/development-boards/microcontroller-boards/met-wi-fi/lilygo-t-hmi-esp32-s3-2.8-inch-ips-tft-display-met-touchscreen
- https://catalog.tinytronics.nl/product_files/006000_HLK-LD2450-Instruction-Manual.pdf

Zoek aanvullende documentatie van Keyestudio voor de specifieke USB-C-breadboardvoeding.

Controleer de exacte boardrevisie, connectorpinout en GPIO-bezetting. Leid geen pinnen af van een ander LilyGO-model.

## Vereisten

1. De T-HMI wordt voorlopig gevoed via USB-C vanaf een pc.
2. De LD2450 wordt gevoed via de 5V-uitgang van de Keyestudio-breadboardvoeding.
3. De modules communiceren via hardware-UART op 256000 baud.
4. De GND van beide circuits moet gemeenschappelijk zijn.
5. De GPIO-ingangen van de ESP32-S3 zijn niet 5V-tolerant.
6. Controleer expliciet het logicaniveau van de LD2450 UART-uitgang.
7. Controleer of de Grove-connector geschikte, vrije GPIO-pinnen beschikbaar stelt en of er conflicten zijn met display, touch, SD-kaart of power management.
8. Indien een aansluiting met de beschikbare kabels niet mogelijk is, geef precies aan welk aanvullend onderdeel noodzakelijk is.
9. De 18650-accu en boostconverter worden in deze fase NIET aangesloten.
10. Zorg dat het stroomverbruik van de LD2450 binnen de specificaties van de breadboardvoeding valt.

## Op te leveren bestanden

Maak in de repository een map docs/hardware met:

- parts.md: volledige onderdelenlijst met wat aanwezig is en wat eventueel ontbreekt.
- pinout.md: geverifieerde pinout van alle benodigde connectoren.
- wiring.md: exacte verbindingen van pin naar pin, inclusief draadkleur waar zinvol.
- power.md: voedingsschema, elektrische beperkingen en batterijplan voor later.
- assembly.md: genummerde bouwinstructies voor iemand met beperkte elektronica-ervaring.
- verification.md: controlelijst vóór inschakelen en een stapsgewijze testprocedure.

Maak daarnaast een duidelijk elektrisch aansluitdiagram, bij voorkeur als SVG, met afzonderlijk aangegeven 5V, 3,3V, GND, TX en RX.

## Werkwijze

Onderzoek eerst de hardware. Maak onderscheid tussen bevestigde feiten en aannames.

Als de boardrevisie of connectorbezetting niet betrouwbaar uit documentatie kan worden vastgesteld, markeer dit als BLOCKED en geef exact aan welke foto of meting nodig is.

Verzin geen GPIO-nummers. Verbind geen onderdelen waarvan polariteit of spanningsniveau niet is vastgesteld.

Schrijf de instructies in het Nederlands. Maak ze concreet: ik wil precies weten welke kabel in welk contact gestoken moet worden.

Lever de documentatie op en eindig met een overzicht van eventuele openstaande hardwarevragen en de eerstvolgende veilige handeling.