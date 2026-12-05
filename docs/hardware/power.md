# Voeding

Pc ? USB-C ? T-HMI. Een tweede USB-bron van 5 V ? USB-C ? breadboardvoeding ? radar. Alleen GND verbindt beide circuits; geen verbinding tussen hun 5 V-rails. Op de foto van de voeding zit de **5V-zijde bij de gele DC-bus**; de zijde bij USB is 3,3 V. Controleer rail en polariteit met de multimeter. De opdruk en onderzijde bepalen hoe hij op het breadboard past; zijn modelnummer is niet op de foto's bevestigd.

De [radarhandleiding](https://catalog.tinytronics.nl/product_files/006000_HLK-LD2450-Instruction-Manual.pdf) noemt 120 mA gemiddeld en een 5 V-bron met capaciteit boven 200 mA. [Keyestudio KS0534](https://docs.keyestudio.com/projects/KS0534/en/latest/docs/KS0534.html) noemt 500 mA bij 5 V en zou daarvoor op papier voldoen, maar identificeer eerst de gefotografeerde voeding als dit model. Meet de spanning ook onder belasting. Een gemiddelde stroom is geen maximum of piekmeting.

De 18650 en 480 mA boost blijven los. Controleer voor een latere batterijversie totaalverbruik en opstartpieken bij lage accuspanning, laadpad, polariteit, beveiliging en terugvoeding. 480 mA is niet automatisch genoeg voor het complete systeem.


## Step-upconverter voor later

![Step-upconverter: zijde met spoel](../../data/pictures/20261205_092537.jpg)

![Step-upconverter: zijde met VO, GND en VI](../../data/pictures/20261205_092549.jpg)

Op de tweede foto staan de aansluitingen van links naar rechts: **VO** (uitgang), **GND** (gemeenschappelijke min) en **VI** (ingang). De gaten hebben nog geen pinheaders. In de [bouwgids](index.html) staan de foto's uitgesneden en kun je ze vergroten. Sluit de accu en converter pas aan nadat de beveiliging, polariteit, uitgangsspanning en benodigde stroom zijn gecontroleerd.
