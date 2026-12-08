#ifndef CONFUSION_MATRIX_H
#define CONFUSION_MATRIX_H


void printConfusionMatrix(void);
void makeHundredFakeClassifications(void);
void makeOneClassificationAndUpdateConfusionMatrix(int);
int calculateDistanceToAllCentrePointsAndSelectWinner(int,int,int);
void resetConfusionMatrix(void);

//Alla olevat funktioiden esittelyt liittyvät randomforestiin
void makeOneRFClassificationAndUpdateConfusionMatrix(int actual_direction, int x, int y, int z);
void printRFConfusionMatrix(void);
void resetRFConfusionMatrix(void);
void makeHundredRFClassifications(int actual_direction);


#endif
