#include <zephyr/kernel.h>
#include <math.h>
#include "confusion.h"
#include "adc.h"
#include "random_forest_model.h" 


// Random Forest confusion matrix
int RF_CM[6][6] = {0};


// Random Forest -koodeja alla:

void makeOneRFClassificationAndUpdateConfusionMatrix(
    int actual_direction,
    int x,
    int y,
    int z)
{
    // Tarkistetaan todellisen luokan numero
    if (actual_direction < 0 || actual_direction >= 6) {
        printk("Invalid actual direction!\n");
        return;
    }

    // Muodostetaan mittaus Random Forestille
    double xyz[3] = {
        (double)x,
        (double)y,
        (double)z
    };

    // Random Forest tekee ennusteen
    int predicted_direction = rf_predict(xyz);
    // Päivitetään confusion matrix
    RF_CM[actual_direction][predicted_direction]++;
}



void makeHundredRFClassifications(int actual_direction)
{
    if (actual_direction < 0 || actual_direction >= 6) {
        printk("Invalid direction!\n");
        return;
    }

    //resetRFConfusionMatrix();

    printk("Starting 100 RF measurements for direction %d\n",
           actual_direction);

    for (int i = 0; i < 100; i++) {

        // Read one accelerometer measurement
        struct Measurement m = readADCValue();

        // Classify and update confusion matrix
        makeOneRFClassificationAndUpdateConfusionMatrix(
            actual_direction,
            m.x,
            m.y,
            m.z);

        // Small delay between measurements
        k_sleep(K_MSEC(100));
    }

    printk("100 measurements completed.\n");

    printRFConfusionMatrix();
}


void printRFConfusionMatrix(void)
{

    printk("\nRandom Forest Confusion Matrix:\n");
    printk("Actual\\Pred\n");
    printk("       0    1    2    3    4    5\n");

    for (int i = 0; i < 6; i++)
    {
        printk("%d: ", i);

        for (int j = 0; j < 6; j++)
        {
            printk("%5d", RF_CM[i][j]);
        }

        printk("\n");

        k_sleep(K_MSEC(100));
    }
}


void resetRFConfusionMatrix(void)
{
    for (int i = 0; i < 6; i++)
    {
        for (int j = 0; j < 6; j++)
        {
            RF_CM[i][j] = 0;
        }
    }
}

void printRFConfusionMatrixForPython(void)
{
    
   // Confusion matrix Pythonia varten

    printk("CM_ALKU\n");

    for(int i = 0; i < 6; i++)
    {
        printk("%d,%d,%d,%d,%d,%d\n",
               RF_CM[i][0],
               RF_CM[i][1],
               RF_CM[i][2],
               RF_CM[i][3],
               RF_CM[i][4],
               RF_CM[i][5]);
    }

    printk("CM_LOPPU\n");
}