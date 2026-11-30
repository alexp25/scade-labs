/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Dense_keras_layers_N128_M32_Tf32.h"

/* keras::layers::Dense */
void Dense_keras_layers_N128_M32_Tf32(
  /* x */
  const array_float32_128 *x,
  /* kernel */
  const array_float32_32_128 *kernel,
  /* bias */
  const array_float32_32 *bias,
  /* y */array_float32_32 * restrict y)
{
  swan_size x1;
  swan_size x2;

  for (x1 = 0; x1 < 32; x1++) {
    (*y)[x1] = (*bias)[x1];
    for (x2 = 0; x2 < 128; x2++) {
      (*y)[x1] = (*y)[x1] + (*x)[x2] * (*kernel)[x2][x1];
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Dense_keras_layers_N128_M32_Tf32.c
*************************************************************$ */
