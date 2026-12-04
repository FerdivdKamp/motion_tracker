# Controle en test

## V??r inschakelen

- [ ] Voedingmodel en stroomcapaciteit bevestigd; de onderzijde past goed en de 5V-rail en GND zijn doorgemeten.
- [ ] Radarconnector en Grove-adapter zijn per ader met continu?teit ge?dentificeerd; geen draadkleur aangenomen.
- [ ] Geen kortsluiting tussen 5V en GND of tussen voedingsrail en signaal; breadboardrijen en onderbroken rails gecontroleerd.
- [ ] Grove VDD3, accu en boost blijven los; radar wordt op de 5V-zijde gevoed.
- [ ] Voor integratie: 3,3 V TTL voor UART is door [Hi-Link](https://hlktech.com/Goods-352.html) gespecificeerd; controleer dat IO18/IO17 niet gelijktijdig voor iets anders in gebruik zijn.

## Afzonderlijke tests

1. Alleen voeding aansluiten en DC meten: ongeveer 5 V tussen de 5V-rail en GND, correcte polariteit. Loskoppelen.
2. Radar met uitsluitend 5V en GND aansluiten; opnieuw inschakelen en circa 5 V tussen radar-5V en GND meten. Bij sterke spanningsval, warmte of rook direct uitschakelen. Loskoppelen.
3. T-HMI apart met USB-datakabel aan de pc aansluiten en herkenning of opstart controleren; zichtbare werking hangt af van de firmware. Loskoppelen.

## Integratie

1. Sluit spanningsloos gemeenschappelijke GND en de gekruiste UART aan volgens [wiring](wiring.md). Controleer nogmaals alle verbindingen.
2. Sluit beide bronnen aan en meet radarvoeding en circa 0 V tussen de GND-punten. Vermijd langdurig een actief UART-signaal naar een niet gevoede ontvanger; onafhankelijke voedingen kunnen tijdens opstarten of uitvallen terugvoeden.
3. Met firmware uit fase 2: hardware-UART RX=18, TX=17, 256000 baud, 8N1. Controleer volledige radarframes met header `AA FF 03 00` en footer `55 CC`, daarna bewegingsdetectie. Test ook een radarcommando en antwoord om de retourrichting te verifi?ren.
4. Geen data: beide voedingen uit; controleer gemeenschappelijke massa, gekruiste signalen, baudrate en firmware. Gebruik eventueel een geschikte 3,3V USB-UART-adapter met ondersteuning voor 256000 baud.
