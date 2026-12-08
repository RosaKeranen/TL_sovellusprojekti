#include <zephyr/kernel.h>
#include <math.h>
#include "confusion.h"
#include "adc.h"
#include "keskipisteet.h"

/* 
  K-means algorithm should provide 6 center points with
  3 values x,y,z. Let's test measurement system with known
  center points. I.e. x,y,z are supposed to have only values
  1 = down and 2 = up
  
  CP matrix is thus the 6 center points got from K-means algoritm
  teaching process. This should actually come from include file like
  #include "KmeansCenterPoints.h"
  
  And measurements matrix is just fake matrix for testing purpose
  actual measurements are taken from ADC when accelerator is connected.
*/ 

// testi keskipisteet, tämän tilalle omat keskipisteet.h kunhan testattu
/*int CP[6][3]={
	                {1,0,0},
						 {2,0,0},
						 {0,1,0},
						 {0,2,0},
						 {0,0,1},
						 {0,0,2}
};*/

// testi mittauksia, tämän tilalle anturin lukemat kunhan testattu
int measurements[6][3]={
	                {1,0,0},
						 {2,0,0},
						 {0,1,0},
						 {0,2,0},
						 {0,0,1},
						 {0,0,2}
};

// tyhjä Confusion Matrix
int CM[6][6]= {0};



void printConfusionMatrix(void)
{
	
   // Confusion matrix Pythonia varten

    printk("CM_ALKU\n");

    for(int i = 0; i < 6; i++)
    {
        printk("%d,%d,%d,%d,%d,%d\n",
               CM[i][0],
               CM[i][1],
               CM[i][2],
               CM[i][3],
               CM[i][4],
               CM[i][5]);
    }

    printk("CM_LOPPU\n");
}


void makeHundredFakeClassifications(void)
{
   /*******************************************
   Jos ja toivottavasti kun teet toteutuksen paloissa eli varmistat ensin,
   että etäisyyden laskenta 6 keskipisteeseen toimii ja osaat valita 6 etäisyydestä
   voittajaksi sen lyhyimmän etäisyyden, niin silloin voit käyttää tätä aliohjelmaa
   varmistaaksesi, että etäisuuden laskenta ja luokittelu toimii varmasti tunnetulla
   itse keksimälläsi sensoridatalla ja itse keksimilläsi keskipisteillä.
   ********/

   // EI KÄYTÖSSÄ ENÄÄN
   // luodaan feikki mittauksia

   for(int i = 0; i < 600; i++)
   {
      int direction = i % 6;

      int testi_x = measurements[direction][0];
      int testi_y = measurements[direction][1];
      int testi_z = measurements[direction][2];

   // lasketaan etäisyydet kuuteen keskipisteeseen
   int voittava = calculateDistanceToAllCentrePointsAndSelectWinner(testi_x, testi_y, testi_z);

   // lisätään confusion matrix-taulukkoon mikä keskipiste voitti suunnan
   CM[direction][voittava-1]++;
   }

   printConfusionMatrix();
} 


void makeOneClassificationAndUpdateConfusionMatrix(int direction)
{
   /**************************************
   Tee toteutus tälle ja voit tietysti muuttaa tämän aliohjelman sellaiseksi,
   että se tekee esim 100 kpl mittauksia tai sitten niin, että tätä funktiota
   kutsutaan 100 kertaa yhden mittauksen ja sen luokittelun tekemiseksi.
   **************************************/

   // sensorin luku ja tulokset CM taulukkoon
   struct Measurement m = readADCValue();
	//printk("x = %d,  y = %d,  z = %d\n",m.x,m.y,m.z);

   // lasketaan etäisyydet kuuteen keskipisteeseen
   int voittava = calculateDistanceToAllCentrePointsAndSelectWinner(m.x, m.y, m.z);

   /* testailua
   printk("Dir=%d  Winner=%d  X=%d Y=%d Z=%d\n",
       direction,
       voittava,
       m.x,
       m.y,
       m.z);
   */

   // lisätään confusion matrix-taulukkoon mikä keskipiste voitti suunnan
   CM[direction][voittava]++;


}

int calculateDistanceToAllCentrePointsAndSelectWinner(int x,int y,int z)
{
   /***************************************
   Tämän aliohjelma ottaa yhden kiihtyvyysanturin mittauksen x,y,z,
   laskee etäisyyden kaikkiin 6 K-means keskipisteisiin ja valitsee
   sen keskipisteen, jonka etäisyys mittaustulokseen on lyhyin.
   ***************************************/
   

   float lyhyin = 9999.9;
   int voittava = 0;

   for(int i = 0; i < 6; i++)
   {
      int uusi_x = x - CP[i][0];
      int uusi_y = y - CP[i][1];
      int uusi_z = z - CP[i][2];

      float etaisyys = sqrt(uusi_x*uusi_x + uusi_y*uusi_y + uusi_z*uusi_z);

      if(etaisyys < lyhyin)
      {
         lyhyin = etaisyys;
         voittava = i;
      }
   }
   // voittavan keskipisteen rivinumero
   return voittava;

}

void resetConfusionMatrix(void)
{
	for(int i=0;i<6;i++)
	{ 
		for(int j = 0;j<6;j++)
		{
			CM[i][j]=0;
		}
	}
}

