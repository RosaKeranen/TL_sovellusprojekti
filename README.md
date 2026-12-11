# Tietoliikenteen sovellusprojekti (syksy 2026) 

Tässä projektissa on tarkoitus suunnitella Nordic nRF5340 Development Kit:llä client, joka mittaa dataa kiihtyvyysanturista ja välittää tietoa langattomasti IoT-reitittimelle. Reititn välittää dataa omalle Linux-palvelimelle, mikä tarjoaa rajapinnat datan jatkokäsittelyyn sekä koneoppimissovelluksiin.

## Projektin tekijät

- Olli-Pekka Heikkinen
- Rosa Keränen

## Projektin tavoite

Projektin tavoitteena oli toteuttaa järjestelmä, joka:

- Mittaa kiihtyvyysdataa ADXL335 (GY-61) -anturilta Nordic nRF5340 kehityskortin avulla
- Välittää datan Bluetooth Low Energyn avulla Raspberry Pi -reitittimelle
- Tallentaa vastaanotetun datan MySQL-tietokantaan Linux-palvelimelle
- Tarjoaa HTTP- ja TCP-pohjaiset rajapinnat datan hakemista varten
- Mahdollistaa datan keräämisen koneoppimismallien opettamiseen
- Opettaa K-means clustering ja Random forest -algoritmit kerätyllä datalla
- Toteuttaa nRF5340:lle asentoluokittelu opetetuilla algoritmeillä

## Arkkitehtuurikuva

![arkkitehtuurikuva1](documents/Arkkitehtuurikuva_01.png)<br>
*Tiedonsiirtoyhteyksiä ja projektin eri komponentteja kuvaava arkkitehtuurikaavio.*

![arkkitehtuurikuva2](documents/Arkkitehtuurikuva_02.png)<br>
*Projektin koneoppimispuolen arkkitehtuurikaavio.*

## Työkalut ja laitteet

| Komponentti           | Teknologia                    |
|-----------------------|-------------------------------|
| Sulautettu alusta     | Nordic nRF5340DK              |
| Kiihtyvyysanturi      | ADXL335 (GY-61)               |
| Langaton tiedonsiirto | Bluetooth Low Energy 5.0      |
| IoT-yhdyskäytävä      | Raspberry Pi                  |
| Palvelin		| Ubuntu Linux	                |
| Tietokanta            | MySQL                         |
| Rajapinnat            | HTTP, PHP, TCP Socket         |
| Ohjelmointikielet     | Python, C                     |
| Ohjelmointiympäristö  | Visual Studio Code		|

# Toteutusta

## Anturidataa BLE-yhteyden yli

Kiihtyvyysanturidatan siirtämiseksi Bluetooth Low Energy (BLE) -yhteyden avulla suoritimme aluksi Nordic Academy – Bluetooth Fundamentals -kurssin. Saimme myös valmista koodia AD-muuntimen käsittelyyn ja datan lähettämiseen BLE:N yli. Ohjelmat integroitiin yhdeksi kokonaisuudeksi, jotta nRF5340:aa pystyttiin hyödyntään kiihtyvyysanturidatan keräykseen.

## Palvelimet, tietokanta, reititin

Projektissa oli käytössä kaksi virtuaalista Ubuntu Linux palvelinta. Toinen oli tarkoitettu testikäyttöön ja toinen tuotantoon. Palvelimille asennettiin MySQL tietokannat, PHP- ja HTTP rajapinnat. Raspberry PI toimi reitittimenä palvelimien ja nRF5340 kortin välissä. Sen tehtävänä oli vastaanottaa BLE dataa, välittää anturidata palvelimille, jotka sitten tallensivat sen tietokantaan.

Palvelimia ja reititintä hallinnoitiin SSH -yhteyden kautta.

Mittauksia otettiin 100 kappaletta jokaisesta kuudesta eri suunnasta (X alas, X ylös, Y alas, Y ylös, Z alas, Z ylös). Data haettiin tietokannasta Pythonilla koodatulla TCP-asiakasohjelmalla, mikä käsitteli ja tallensi sen CSV -tiedostoksi.

## K-means clustering ja Random forest - Python

Projektissa perehdyttiin K-means algoritmiin, mitä käytettiin kiihtyvyysanturidatan luokitteluun. Tavoitteena oli toteuttaa K-means ohjelema itse Pythonilla,itse kerätyistä näytteistä. Ohjelma luokittelee annetun datan 6 eri klusteriin, jotka vastaavat kiihtyvyysanturin kuutta eri suuntaa. Ohjelma tuotti keskipisteet.h tiedoston, jota käytettiin myöhemmin k-means luokittelun toteuttamiseen Nordicin alustalla.

Projektissa perehdyttiin myös Random forest algoritmiin kiihtyvyysanturidatan luokittelussa. Tavoitteena oli tutustua valmiiksi annettuun Python koodiin, jonka jälkeen opetuksena syntynyt Random Forest rakenne piti tallentaa .h tiedostoon. Tätä tiedostoa sitten käytettiin datan lokerointiin Nordic alustalla. 

## Luokittelu algoritmit - Nordic nRF5340

K-means algoritmin toteuttamiseen Nordicilla käytettiin aiemmin Pythonilla tuotettua keskipisteet.h tiedostoa. Ohjelma prosessoi kiihtyvyysanturista luettua dataa, luokittelee sen keskipisteet.h tiedoston avulla, ja lähettää tuloksena saadun confusion matrix taulukon sarjaportista Python ohjelmalle visualisointia varten.

Ja sama homma Random forest luokittelulla. Ohjelma hyödyntää opetuksen tuloksena saatua .h -tiedostoa, mittaa kiihtyvyysanturista dataa, luokittelee sille oikean suunnan, laatii confusion matrixin ja lähettää Python ohjelmalle visualisointia varten. 

## Confusion Matrix

Algoritmien opetuksen tuloksina voidaan toteuttaa asentoluokittelu. Luokittelijan toimivuutta havainnollistetaan Confusion Matrixilla. Otetaan kiihtyvyysanturilta 100kpl mittauksia oikeasta suunnasta ja verrataan niitä algoritmin ennustamiin tuloksiin. Jos tiedetty oikea suunta ja algoritmin arvaus on valtaosin sama, luokittelija toimii.

![CM_Kmeans](documents/CM_kmeans.png)<br>
*Confusion Matrix K-means algoritmin tuloksista*


![RF_CM_kuva](documents/RF_CM_kuva.png)<br>
*Confusion Matrix Random Forest luokittelun tuloksista*

## Yhteenveto lopputuloksista

Projekti antoi hyvät valmiudet langattomiin tiedonsiirtoprotokolliin. Sekä K-means että Random Forest menetelmällä tehdyt luokittelijat toimivat hyvin.

## Posteri

Posteri -muotoinen yhteenveto projektista: [PDF](documents/TVT25SPL_Ryhma_27.pdf)
