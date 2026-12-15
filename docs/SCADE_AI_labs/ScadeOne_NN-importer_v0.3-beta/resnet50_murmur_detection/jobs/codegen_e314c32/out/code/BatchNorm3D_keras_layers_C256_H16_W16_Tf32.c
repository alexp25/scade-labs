/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_imported_functions.h"
#include "swan_sensors.h"
#include "swan_consts.h"
#include "BatchNorm3D_keras_layers_C256_H16_W16_Tf32.h"

/* keras::layers::BatchNorm3D */
void BatchNorm3D_keras_layers_C256_H16_W16_Tf32(
  /* x */
  const array_float32_256_16_16 *x,
  /* scale */
  const array_float32_256 *scale,
  /* offset */
  const array_float32_256 *offset,
  /* mean */
  const array_float32_256 *mean,
  /* variance */
  const array_float32_256 *variance,
  /* epsilon */swan_float32 epsilon,
  /* y */array_float32_256_16_16 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_256 x4;

  for (x1 = 0; x1 < 256; x1++) {
    x4[x1] = (*variance)[x1] + epsilon;
  }
  for (x1 = 0; x1 < 16; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      for (x3 = 0; x3 < 256; x3++) {
        (*y)[x1][x2][x3] = ((*x)[x1][x2][x3] - (*mean)[x3]) / sqrt_c32_math(
            x4[x3]) * (*scale)[x3] + (*offset)[x3];
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** BatchNorm3D_keras_layers_C256_H16_W16_Tf32.c
*************************************************************$ */
