#ifndef ADC_H_KJJ
#define ADC_H_KJJ

extern uint16_t suunta;

struct Measurement
{
   uint16_t s;
   uint16_t x;
   uint16_t y;
   uint16_t z;
};

int initializeADC(void);
struct Measurement readADCValue(void);
void printDebugInfo(void);


#endif



