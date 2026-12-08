import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


# Luetaan mittausdata CSV tiedostosta
df = pd.read_csv('mittausdata.csv')
oikeaData = df[['sensorvalue_x','sensorvalue_y','sensorvalue_z']].to_numpy()


# Jos count = None eli ei arvoa, if-lausetta ei suoriteta. Mutta count = 0 suorittaa if-lauseen
# Olisi hyvä laittaa koodin alkuun count = None, jotta ensimmäisessä arvonnassa saadaan kuusi keskipistettä!
# Jos pisteiden etäisyyksiä mitatessa jollekin pisteelle tulee countiksi 0, tällöin toteutuu tuo "arvo vain yksi" -juttu

# Tässä alla kuuden keskipisteen arvonta

keskipisteet = np.zeros((6,3))
suurinArvo = np.max(oikeaData, axis=0)
pieninArvo = np.min(oikeaData, axis=0)

def keskipisteArvonta():
    keskipisteet = np.random.uniform(pieninArvo, suurinArvo, size=(6,3))
    #print("Suurin arvo: \n", suurinArvo)
    #print("Pienin arvo: \n", pieninArvo)
    #print("Keskipisteet: \n", keskipisteet)

    return keskipisteet

# Tässä alla yhden keskipisteen arvonta

yksiKeskipiste = None

def yksiKeskipisteArvonta():
    yksiKeskipiste = np.random.uniform(pieninArvo, suurinArvo, size=(1,3))
    #print("Suurin arvo: \n", suurinArvo)
    #print("Uusi keskipiste: \n", yksiKeskipiste)

    return yksiKeskipiste


# Funktio 3D pisteiden Euclidiseen etäisyyksien laskemiseen

def etaisyys_3d(datapiste, keskipiste):
   
    uusi_x = (datapiste[0] - keskipiste[0])**2
    uusi_y = (datapiste[1] - keskipiste[1])**2
    uusi_z = (datapiste[2] - keskipiste[2])**2

    etaisyys = np.sqrt(uusi_x + uusi_y + uusi_z)

    return etaisyys

# K-means - looppailua

kierrokset = 20
voitoEtaisyydet = np.zeros(6) #vain yksi arvo per mitattu keskipiste
kumuSumma = np.zeros((6,4))
arvonta = keskipisteArvonta()

rivit_D = np.size(oikeaData, 0)
rivit_KP = np.size(arvonta, 0)


for i in range(kierrokset):

    for rd in range(rivit_D):
        # Lasketaan etäisyydet keskipisteiden ja datapisteiden välillä
        # ja luokitellaan voittaneet
        for rkp in range(rivit_KP):
            etaisyys = etaisyys_3d(oikeaData[rd],arvonta[rkp])
            voitoEtaisyydet[rkp] = etaisyys
        voittavaPiste = np.argmin(voitoEtaisyydet)
        kumuSumma[voittavaPiste,3] += 1
        dataRivi = oikeaData[rd]
        kumuSumma[voittavaPiste, :3] += dataRivi

    #print("KumuSumma ennen 0 tarkistusta, kierros", i,":\n", kumuSumma)

    # Tähän uuden pisteen arvonta, jos count jollain pisteellä / pisteillä on 0
    rivit_kumusumma = np.size(kumuSumma, 0)
    for jotain in range(rivit_kumusumma):
        if kumuSumma[jotain, 3] == 0:
            yksiKeskipiste = yksiKeskipisteArvonta()
            kumuSumma[jotain, :3] = yksiKeskipiste
            print("Uusi keskipiste ",jotain, ":", yksiKeskipiste)

    # Lasketaan uudet keskipisteet voitettujen pisteiden keskiarvoista
    uudet_KP = np.zeros((6,3))
        
    R,S = uudet_KP.shape
    for r in range(R):
        # alla oleva if: jos tämän pisteen count = 0, hypätään elseen
        if kumuSumma[r,3] != 0:
            for s in range(S):                
                keskiarvo = kumuSumma[r,s] / kumuSumma[r,3]
                uudet_KP[r,s] = keskiarvo
        # alla oleva else: pelkkä kumuSumman x,y,z tulee mukaan uudet_KP:hen ilman keskiarvolaskentaa
        else:
            uudet_KP[r,:3] = kumuSumma[r,:3]
    
    # Määritellään uudet keskipisteet seuraavaa kierrosta varten
    #print("KumuSumma kierros", i,":\n", kumuSumma)
    #print("Kierros ", i,":\n",uudet_KP)
    arvonta = uudet_KP

    # nollataan asioita kierroksen lopuksi
    voitoEtaisyydet = np.zeros((6,1)) 
    kumuSumma = np.zeros((6,4))


# Järjestetään keskipisteet ja kirjoitetaan tiedostoon

jarjestetty = np.array([
    uudet_KP[np.argmax(uudet_KP[:, 0])],  # suurin x
    uudet_KP[np.argmin(uudet_KP[:, 0])],  # pienin x
    uudet_KP[np.argmax(uudet_KP[:, 1])],  # suurin y
    uudet_KP[np.argmin(uudet_KP[:, 1])],  # pienin y
    uudet_KP[np.argmax(uudet_KP[:, 2])],  # suurin z
    uudet_KP[np.argmin(uudet_KP[:, 2])]   # pienin z
])

with open("keskipisteet.h", "w") as f:
    rows, cols = jarjestetty.shape

    f.write(f"#ifndef KESKIPISTEET_H\n#define KESKIPISTEET_H\n\nstatic const int CP[{rows}][{cols}] = {{\n")

    for i, row in enumerate(jarjestetty):
        values = ", ".join(str(int(v)) for v in row)

        if i < rows - 1:
            f.write(f"    {{{values}}},\n")
        else:
            f.write(f"    {{{values}}}\n")

    f.write("};\n\n#endif")


# 3D kuvaaja

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection="3d")

ax.scatter(oikeaData[:,0], oikeaData[:,1], oikeaData[:,2],color='blue', alpha=0.3)

ax.scatter(uudet_KP[:,0], uudet_KP[:,1], uudet_KP[:,2],color='red', s=50,)

plt.show()