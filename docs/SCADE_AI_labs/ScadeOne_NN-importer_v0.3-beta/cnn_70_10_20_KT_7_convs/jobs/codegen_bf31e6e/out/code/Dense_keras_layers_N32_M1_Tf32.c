/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Dense_keras_layers_N32_M1_Tf32.h"

/* keras::layers::Dense */
void Dense_keras_layers_N32_M1_Tf32(
  /* x */
  const array_float32_32 *x,
  /* kernel */
  const array_float32_1_32 *kernel,
  /* bias */
  const array_float32_1 *bias,
  /* y */array_float32_1 * restrict y)
{
  swan_size x1;

  (*y)[0] = (*bias)[0];
  for (x1 = 0; x1 < 32; x1++) {
    (*y)[0] = (*y)[0] + (*x)[x1] * (*kernel)[x1][0];
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Dense_keras_layers_N32_M1_Tf32.c
*************************************************************$ */
